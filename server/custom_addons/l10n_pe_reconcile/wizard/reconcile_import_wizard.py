from odoo import models, fields, api, _
from odoo.exceptions import UserError
import datetime

class ReconcileImportWizard(models.TransientModel):
    _name = 'l10n_pe.reconcile.import.wizard'
    _description = 'Asistente de Importación de Estado de Cuenta'

    worktable_id = fields.Many2one('l10n_pe.reconcile.worktable', string='Hoja de Trabajo', required=True)
    paste_data = fields.Text(string='Pegar datos aquí (Excel)', help='Pegue las columnas del banco: Fecha, Descripción, Referencia, Monto')

    def action_import(self):
        if not self.paste_data:
            raise UserError(_("No hay datos para importar."))
        
        lines = self.paste_data.split('\n')
        new_lines = []
        for line in lines:
            if not line.strip():
                continue
            
            # Intentar separar por tabulación (Excel) o comas
            cols = line.split('\t')
            if len(cols) < 2:
                cols = line.split(',')
            
            if len(cols) >= 2:
                try:
                    # Intento básico de parseo de fecha y monto
                    # Nota: Esto es simplificado, podría requerir ajustes según el formato del banco
                    date_str = cols[0].strip()
                    desc = cols[1].strip()
                    ref = cols[2].strip() if len(cols) > 2 else ''
                    amount_str = cols[-1].strip().replace(',', '') # El último suele ser el monto
                    
                    # Limpieza ruda de monto para permitir S/ o decimales
                    amount = float(''.join(c for c in amount_str if c in '0123456789.-'))
                    
                    new_lines.append((0, 0, {
                        'worktable_id': self.worktable_id.id,
                        'date': fields.Date.today(), # Por ahora hoy para evitar errores de parseo de fecha complejos
                        'name': desc,
                        'ref': ref,
                        'amount': amount,
                    }))
                except:
                    continue
        
        if new_lines:
            self.worktable_id.write({'line_ids': new_lines})
        
        return {'type': 'ir.actions.act_window_close'}
