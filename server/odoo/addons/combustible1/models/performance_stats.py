from odoo import models, fields, api

class FuelPerformanceStats(models.Model):
    _name = 'fuel.performance.stats'
    _description = 'Estadísticas de Rendimiento de Combustible'
    _order = 'date desc'

    vehicle_id = fields.Many2one('combustible.vehicle', string='Vehículo', required=True, ondelete='cascade')
    date = fields.Date(string='Fecha de Cálculo', default=fields.Date.context_today)
    
    # Datos del periodo (ej. últimos 10 registros)
    total_fuel_added = fields.Float(string='Total Galones Abastecidos')
    total_usage = fields.Float(string='Total Trabajo (Hr/KM)')
    
    real_consumption_rate = fields.Float(string='Consumo Real Promedio', digits=(16, 3))
    theoretical_rate = fields.Float(string='Consumo Teórico')
    
    deviation_amount = fields.Float(string='Desviación (Gal)')
    deviation_percentage = fields.Float(string='Porcentaje de Desvío (%)')

class CombustibleVehicle(models.Model):
    _inherit = 'combustible.vehicle'

    # Campos agregados para la pestaña de eficiencia
    avg_real_consumption = fields.Float(string='Consumo Real Promedio (Campo)', digits=(16, 3), tracking=True)
    performance_status = fields.Selection([
        ('excellent', 'Eficiente (Bajo Consumo)'),
        ('normal', 'Operación Normal'),
        ('warning', 'Sobreconsumo Ligero'),
        ('critical', 'Sobreconsumo Crítico (Revisar Maquinaria)')
    ], string='Estado de Rendimiento', compute='_compute_performance_status', store=True)
    
    performance_history_ids = fields.One2many('fuel.performance.stats', 'vehicle_id', string='Historial de Rendimiento')

    @api.depends('avg_real_consumption', 'consumption_rate')
    def _compute_performance_status(self):
        for record in self:
            if not record.consumption_rate or not record.avg_real_consumption:
                record.performance_status = 'normal'
                continue
            
            diff = (record.avg_real_consumption / record.consumption_rate) - 1
            if diff <= 0:
                record.performance_status = 'excellent'
            elif diff <= 0.10:
                record.performance_status = 'normal'
            elif diff <= 0.25:
                record.performance_status = 'warning'
            else:
                record.performance_status = 'critical'

    def action_update_performance_stats(self):
        """ Método para recalcular las estadísticas basadas en los últimos registros """
        for vehicle in self:
            # Tomamos los últimos 10 registros cerrados
            logs = self.env['fuel.log'].search([
                ('vehicle_id', '=', vehicle.id),
                ('state', '=', 'done')
            ], limit=10, order='date desc, id desc')
            
            if not logs or len(logs) < 2:
                continue
            
            total_added = sum(logs.mapped('fuel_added'))
            # Para el trabajo, calculamos la diferencia entre el más antiguo y el más reciente del lote
            total_usage = sum(logs.mapped('usage_amount'))
            
            if total_usage > 0:
                real_rate = total_added / total_usage
                
                # Crear registro en el historial
                deviation_per = 0
                if vehicle.consumption_rate > 0:
                    deviation_per = ((real_rate / vehicle.consumption_rate) - 1) * 100

                self.env['fuel.performance.stats'].create({
                    'vehicle_id': vehicle.id,
                    'total_fuel_added': total_added,
                    'total_usage': total_usage,
                    'real_consumption_rate': real_rate,
                    'theoretical_rate': vehicle.consumption_rate,
                    'deviation_percentage': deviation_per
                })
                
                # Actualizar el promedio en el vehículo
                vehicle.avg_real_consumption = real_rate
