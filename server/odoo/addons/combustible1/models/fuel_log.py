from odoo import models, fields, api
from odoo.exceptions import UserError
from markupsafe import Markup

class FuelLog(models.Model):
    _name = 'fuel.log'
    _description = 'Jornada Diaria de Combustible'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date desc, id desc'

    # --- DATOS DE ASIGNACIÓN (ADMIN) ---
    name = fields.Char(string='Referencia', required=True, copy=False, readonly=True, default='Nuevo')
    date = fields.Date(string='Fecha', default=fields.Date.context_today, required=True, tracking=True)
    
    vehicle_id = fields.Many2one('combustible.vehicle', string='Vehículo Asignado', required=True, tracking=True)
    measurement_type = fields.Selection(related='vehicle_id.measurement_type', string='Tipo de Medición', store=True)
    employee_id = fields.Many2one('hr.employee', string='Operador Responsable', required=True, tracking=True)
    
    # El Admin entrega el vehículo con estos galones adicionales
    fuel_added = fields.Float(string='Galones Entregados (Inicio)', help="Cantidad de combustible abastecido al iniciar la jornada.")
    total_fuel = fields.Float(string='Total en Tanque (Carga Real)', compute='_compute_total_fuel', store=True, help="Suma de lo que tenía + lo entregado.")

    # --- DATOS DE CIERRE (OPERADOR) ---
    start_reading = fields.Float(string='Lectura Inicial', readonly=True, help="Se jala automáticamente del vehículo.")
    start_fuel_level = fields.Float(string='Combustible Inicial', readonly=True, help="Nivel de combustible al iniciar la jornada.")
    end_reading = fields.Float(string='Lectura Final (Fin de Turno)', tracking=True)
    notes = fields.Text(string='Observaciones de Jornada', default='Ninguno', tracking=True)
    
    # --- CALCULOS AUTOMATICOS ---
    usage_amount = fields.Float(string='Uso Horas/KM', compute='_compute_totals', store=True)
    theoretical_consumption = fields.Float(string='Consumo (Gal)', compute='_compute_totals', store=True)
    remaining_fuel = fields.Float(string='Saldo Final (Gal)', compute='_compute_totals', store=True, help="Combustible que queda en el tanque al cerrar.")
    
    state = fields.Selection([
        ('draft', 'Asignado (En Curso)'),
        ('done', 'Finalizado (Cerrado)')
    ], string='Estado de Jornada', default='draft', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nuevo') == 'Nuevo':
                vals['name'] = self.env['ir.sequence'].next_by_code('fuel.log') or 'Nuevo'
            
            # Inicialización forzada de lecturas si no vienen en el vals
            if 'vehicle_id' in vals:
                vehicle = self.env['combustible.vehicle'].browse(vals['vehicle_id'])
                if 'start_reading' not in vals:
                    vals['start_reading'] = vehicle.current_reading
                if 'start_fuel_level' not in vals:
                    vals['start_fuel_level'] = vehicle.current_fuel
                    
        return super(FuelLog, self).create(vals_list)

    def write(self, vals):
        """Registra cambios en fuel_added para trazabilidad de correcciones"""
        for record in self:
            # Si se está modificando fuel_added y el registro ya existe
            if 'fuel_added' in vals and record.fuel_added != vals['fuel_added']:
                old_value = record.fuel_added
                new_value = vals['fuel_added']
                user_name = self.env.user.name
                
                # Registrar el cambio en el chatter para auditoría
                message = Markup(f"""
                <p><strong>⚠️ Corrección de Abastecimiento</strong></p>
                <ul>
                    <li><strong>Usuario:</strong> {user_name}</li>
                    <li><strong>Valor anterior:</strong> {old_value} galones</li>
                    <li><strong>Valor nuevo:</strong> {new_value} galones</li>
                    <li><strong>Diferencia:</strong> {new_value - old_value:+.2f} galones</li>
                </ul>
                <p><em>Este cambio se registra para mantener la trazabilidad del inventario.</em></p>
                """)
                record.message_post(
                    body=message, 
                    subject="Corrección de Combustible Entregado",
                    subtype_xmlid='mail.mt_note'
                )
        
        return super(FuelLog, self).write(vals)

    @api.constrains('vehicle_id', 'state')
    def _check_unique_vehicle_session(self):
        for record in self:
            if record.state == 'draft':
                domain = [
                    ('vehicle_id', '=', record.vehicle_id.id),
                    ('state', '=', 'draft'),
                    ('id', '!=', record.id)
                ]
                if self.search_count(domain) > 0:
                    raise UserError(f"El vehículo {record.vehicle_id.name} ya tiene una jornada abierta.")

    @api.constrains('employee_id', 'state')
    def _check_unique_employee_session(self):
        for record in self:
            if record.state == 'draft':
                domain = [
                    ('employee_id', '=', record.employee_id.id),
                    ('state', '=', 'draft'),
                    ('id', '!=', record.id)
                ]
                if self.search_count(domain) > 0:
                    raise UserError(f"El operador {record.employee_id.name} ya tiene una jornada abierta.")

    @api.constrains('usage_amount', 'vehicle_id', 'state')
    def _check_usage_limits(self):
        for record in self:
            if record.state == 'done':
                # 1. Seguridad: No más de 24 horas por turno si es horómetro
                if record.vehicle_id.measurement_type == 'hours' and record.usage_amount > 24:
                    raise UserError(f"ERROR DE LECTURA:\nEl trabajo realizado ({record.usage_amount} hrs) supera las 24 horas. "
                                    f"Verifique que el horómetro final sea correcto.")
                
                # 2. Seguridad: Límite razonable para KM (ej. 1000km)
                if record.vehicle_id.measurement_type == 'km' and record.usage_amount > 1000:
                    raise UserError(f"ERROR DE LECTURA:\nEl kilometraje recorrido ({record.usage_amount} km) parece excesivo. "
                                    f"Verifique su lectura final.")

    @api.constrains('fuel_added', 'start_fuel_level', 'vehicle_id')
    def _check_tank_capacity(self):
        for record in self:
            capacity = record.vehicle_id.tank_capacity
            if capacity > 0 and (record.start_fuel_level + record.fuel_added) > capacity:
                raise UserError(f"CAPACIDAD EXCEDIDA:\n"
                                f"El vehículo '{record.vehicle_id.name}' tiene capacidad para {capacity} galones.\n"
                                f"Está intentando cargar un total de {record.start_fuel_level + record.fuel_added} galones "
                                f"({record.start_fuel_level} inicial + {record.fuel_added} entregado).")

    @api.onchange('vehicle_id')
    def _onchange_vehicle_id(self):
        if self.vehicle_id:
            # Al asignar, el sistema jala la lectura actual del vehículo
            self.start_reading = self.vehicle_id.current_reading
            self.start_fuel_level = self.vehicle_id.current_fuel

    @api.depends('start_fuel_level', 'fuel_added')
    def _compute_total_fuel(self):
        for record in self:
            record.total_fuel = record.start_fuel_level + record.fuel_added

    @api.depends('end_reading', 'start_reading', 'vehicle_id', 'vehicle_id.consumption_rate')
    def _compute_totals(self):
        for record in self:
            # 1. Trabajo Realizado (Horómetro o KM)
            record.usage_amount = max(record.end_reading - record.start_reading, 0.0) if record.end_reading else 0.0
            
            # 2. Consumo Teórico según fórmula solicitada
            rate = record.vehicle_id.consumption_rate or 0.0
            if record.vehicle_id.measurement_type == 'hours':
                 # FÓRMULA MIRA: (Uso) x Consumo por Hora + 5%
                 record.theoretical_consumption = (record.usage_amount * rate) * 1.05
            else:
                 # FÓRMULA KM: (Factor / 100) x KM Recorridos
                 record.theoretical_consumption = (rate / 100.0) * record.usage_amount
            
            # 3. Saldo Final que queda para mañana
            record.remaining_fuel = max((record.start_fuel_level + record.fuel_added) - record.theoretical_consumption, 0.0)

    def action_close_log(self):
        """ Este método lo presiona el Operador al final del día """
        for record in self:
            if not record.end_reading or record.end_reading <= record.start_reading:
                 raise UserError(f"Por favor, ingrese una lectura final válida (mayor a {record.start_reading}).")

            # --- 1. Descontar Inventario si hubo abastecimiento (con permisos de admin) ---
            if record.fuel_added > 0:
                record.sudo()._create_stock_move(record)

            # --- 2. Actualizar el Maestro del Vehículo (USAMOS sudo para evitar error de acceso) ---
            # El combustible baja según el uso (Nivel Anterior + Añadido - Consumido)
            new_fuel_level = (record.start_fuel_level + record.fuel_added) - record.theoretical_consumption
            
            record.vehicle_id.sudo().write({
                'current_reading': record.end_reading,
                'current_fuel': max(new_fuel_level, 0.0)
            })
            
            
            record.state = 'done'
            
            # --- 3. Actualizar Estadísticas de Rendimiento ---
            record.vehicle_id.action_update_performance_stats()

            # Notificar en el chatter quién cerró la jornada
            user_name = self.env.user.name
            if self.env.user.has_group('combustible1.group_combustible_manager'):
                record.message_post(body=Markup(f"<p>🏁 <strong>Jornada Cerrada y Validada por Administrador:</strong> {user_name}</p>"), subtype_xmlid='mail.mt_note')
            else:
                record.message_post(body=Markup(f"<p>✅ <strong>Jornada Finalizada por el Operador:</strong> {user_name}</p>"), subtype_xmlid='mail.mt_note')

    def action_confirm_fuel_delivery(self):
        """ Valida la entrega inicial de combustible """
        self.ensure_one()
        if self.fuel_added <= 0:
            raise UserError("Por favor, ingrese la cantidad de combustible a entregar antes de validar.")
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': '¡Combustible Entregado!',
                'message': f'Se han registrado {self.fuel_added} galones para {self.vehicle_id.name}. El registro ha sido guardado.',
                'type': 'success',
                'sticky': False,
            }
        }

    def _create_stock_move(self, record):
        """ 
        Método de Alta Seguridad para Odoo 19: 
        Usa Stock Scrap para garantizar la salida inmediata del inventario.
        """
        # 1. Verificamos que el producto y la ubicación existan en el vehículo
        v = record.vehicle_id
        if not v.fuel_type_id or not v.fuel_location_id:
             raise UserError(f"ERROR DE CONFIGURACIÓN en {v.name}:\n\n"
                             f"- Combustible: {'OK' if v.fuel_type_id else 'FALTA ASIGNAR'}\n"
                             f"- Almacén de Origen: {'OK' if v.fuel_location_id else 'FALTA ASIGNAR'}\n\n"
                             f"Por favor, configure estos datos en el menú de Vehículos.")
        
        # 2. Creamos el registro de salida (Scrap)
        # Esto genera automáticamente el movimiento de stock y lo valida
        scrap_vals = {
            'product_id': record.vehicle_id.fuel_type_id.id,
            'scrap_qty': record.fuel_added,
            'location_id': record.vehicle_id.fuel_location_id.id,
            'product_uom_id': record.vehicle_id.fuel_type_id.uom_id.id,
            'origin': record.name, # Referencia a la jornada GAS/2026/XXXX
        }
        
        try:
            scrap = self.env['stock.scrap'].sudo().create(scrap_vals)
            scrap.action_validate()
        except Exception as e:
            raise UserError(f"No se pudo descontar el stock: {str(e)}")
