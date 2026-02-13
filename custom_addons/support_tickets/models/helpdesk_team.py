from odoo import models, fields, api

class SupportTeam(models.Model):
    _name = 'support.team'
    _description = 'Support Team'
    _order = 'sequence, name'

    name = fields.Char('Team Name', required=True)
    active = fields.Boolean(default=True)
    sequence = fields.Integer(default=10)
    color = fields.Integer('Color Index')
    member_ids = fields.Many2many('res.users', string='Team Members')
    manager_id = fields.Many2one('res.users', string='Team Manager')
    last_assigned_user_id = fields.Many2one('res.users', string='Last Assigned User', help="Used for round-robin assignment")
