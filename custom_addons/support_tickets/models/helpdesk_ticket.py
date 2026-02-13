# -*- coding: utf-8 -*-
from odoo import models, fields, api
import datetime

class SupportTicket(models.Model):
    _name = 'support.ticket'
    _description = 'Support Ticket'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'priority desc, id desc'

    name = fields.Char(string='Subject', required=True, tracking=True)
    ticket_ref = fields.Char(string='Reference', readonly=True, copy=False, default='New')
    description = fields.Html(string='Description')
    
    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Medium'),
        ('2', 'High'),
        ('3', 'Urgent'),
    ], string='Priority', default='1', tracking=True)
    
    kanban_state = fields.Selection([
        ('normal', 'Grey'),
        ('done', 'Green'),
        ('blocked', 'Red'),
    ], string='Kanban State', default='normal', tracking=True)

    color = fields.Integer(string='Color Index')
    user_id = fields.Many2one('res.users', string='Assigned to', tracking=True, default=lambda self: self.env.user)
    team_id = fields.Many2one('support.team', string='Team', tracking=True, default=lambda self: self._default_team())
    stage_id = fields.Many2one('support.stage', string='Stage', tracking=True, group_expand='_read_group_stage_ids', default=lambda self: self._default_stage())
    partner_id = fields.Many2one('res.partner', string='Customer', tracking=True)
    partner_phone = fields.Char(related='partner_id.phone', string='Customer Phone', readonly=False, store=True)
    partner_email = fields.Char(related='partner_id.email', string='Customer Email', readonly=False, store=True)

    @api.model
    def _default_team(self):
        return self.env['support.team'].search([], limit=1, order='sequence')

    @api.model
    def _default_stage(self):
        stage = self.env['support.stage'].search([('is_new', '=', True)], limit=1)
        if not stage:
            stage = self.env['support.stage'].search([], limit=1, order='sequence')
        return stage

    active = fields.Boolean(default=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('ticket_ref', 'New') == 'New':
                vals['ticket_ref'] = self.env['ir.sequence'].next_by_code('support.ticket') or 'New'
        return super().create(vals_list)

    @api.model
    def _read_group_stage_ids(self, stages, domain, order=None):
        return self.env['support.stage'].search([], order=order)

    @api.model
    def get_helpdesk_dashboard_stats(self):
        """Returns dashboard statistics"""
        uid = self.env.uid
        today = fields.Date.today()
        seven_days_ago = today - datetime.timedelta(days=7)

        def get_counts(domain):
            count = self.search_count(domain)
            return {'count': count, 'hours': 24 if count > 0 else 0, 'failed': 0}

        my_all_domain = [('user_id', '=', uid), ('stage_id.is_close', '=', False)]
        my_high_domain = my_all_domain + [('priority', 'in', ['2', '3'])]
        my_urgent_domain = my_all_domain + [('priority', '=', '3')]

        today_start = datetime.datetime.combine(today, datetime.time.min)
        seven_days_start = datetime.datetime.combine(seven_days_ago, datetime.time.min)
        
        today_closed_domain = [('stage_id.is_close', '=', True), ('write_date', '>=', fields.Datetime.to_string(today_start))]
        seven_days_domain = [('stage_id.is_close', '=', True), ('write_date', '>=', fields.Datetime.to_string(seven_days_start))]

        return {
            'my_all': get_counts(my_all_domain),
            'my_high': get_counts(my_high_domain),
            'my_urgent': get_counts(my_urgent_domain),
            'today': {'count': self.search_count(today_closed_domain), 'success': 100, 'rating': 5},
            '7days': {'count': self.search_count(seven_days_domain), 'success': 80, 'rating': 4.5},
            'helpdesk_target_closed': 10,
            'helpdesk_target_success': 85,
            'helpdesk_target_rating': 4.5,
            'success_rate_enable': True,
            'rating_enable': True,
            'show_demo': False,
        }
