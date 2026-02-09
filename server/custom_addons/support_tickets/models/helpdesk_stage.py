from odoo import models, fields

class SupportStage(models.Model):
    _name = 'support.stage'
    _description = 'Support Ticket Stage'
    _order = 'sequence, id'

    name = fields.Char('Stage Name', required=True, translate=True)
    sequence = fields.Integer(default=10)
    is_close = fields.Boolean('Is a Close Stage', help="Tickets in this stage are considered resolved.")
    is_new = fields.Boolean('Is a New Stage')
    fold = fields.Boolean('Folded in Kanban', help="If enabled, this stage will be folded in the Kanban view.")
    team_ids = fields.Many2many('support.team', string='Teams', help="Limit this stage to certain teams")
