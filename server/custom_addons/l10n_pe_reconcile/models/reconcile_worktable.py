from odoo import models, fields, api, _
from odoo.exceptions import UserError

class ReconcileWorktable(models.Model):
    _name = 'l10n_pe.reconcile.worktable'
    _description = 'Hoja de Trabajo de Conciliación (Perú)'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Referencia', required=True, copy=False, readonly=True, index=True, default=lambda self: _('Nuevo'))
    journal_id = fields.Many2one('account.journal', string='Banco/Caja', required=True, domain=[('type', 'in', ('bank', 'cash'))])
    company_id = fields.Many2one('res.company', string='Compañía', default=lambda self: self.env.company)
    date_from = fields.Date(string='Desde', required=True)
    date_to = fields.Date(string='Hasta', required=True)
    state = fields.Selection([
        ('draft', 'Borrador'),
        ('confirmed', 'Confirmado'),
        ('cancelled', 'Cancelado')
    ], string='Estado', default='draft', tracking=True)
    
    line_ids = fields.One2many('l10n_pe.reconcile.worktable.line', 'worktable_id', string='Líneas del Estado de Cuenta')
    
    balance_start = fields.Monetary(string='Saldo Inicial Banco', currency_field='currency_id')
    balance_end_real = fields.Monetary(string='Saldo Final Banco', currency_field='currency_id')
    
    currency_id = fields.Many2one('res.currency', related='journal_id.currency_id')

    @api.model
    def create(self, vals):
        if vals.get('name', _('Nuevo')) == _('Nuevo'):
            vals['name'] = self.env['ir.sequence'].next_by_code('l10n_pe.reconcile.worktable') or _('Nuevo')
        return super(ReconcileWorktable, self).create(vals)

    def action_confirm(self):
        for rec in self:
            rec.state = 'confirmed'

    def action_draft(self):
        for rec in self:
            rec.state = 'draft'

class ReconcileWorktableLine(models.Model):
    _name = 'l10n_pe.reconcile.worktable.line'
    _description = 'Línea de Hoja de Trabajo'

    worktable_id = fields.Many2one('l10n_pe.reconcile.worktable', string='Hoja de Trabajo', ondelete='cascade')
    date = fields.Date(string='Fecha', required=True)
    name = fields.Char(string='Descripción', required=True)
    ref = fields.Char(string='Referencia/Operación')
    amount = fields.Monetary(string='Monto', required=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', related='worktable_id.currency_id')
    
    # Vinculación con Odoo
    aml_ids = fields.Many2many('account.move.line', string='Apuntes Contables Relacionados', 
                               domain="[('account_id.reconcile', '=', True), ('reconciled', '=', False)]")
    
    is_reconciled = fields.Boolean(string='Reconciliado', default=False)
    
    @api.depends('aml_ids', 'amount')
    def _compute_residual(self):
        for line in self:
            aml_amount = sum(line.aml_ids.mapped('balance'))
            line.residual = line.amount - aml_amount

    residual = fields.Monetary(string='Diferencia', compute='_compute_residual', currency_field='currency_id')
