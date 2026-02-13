# -*- coding: utf-8 -*-
{
    'name': 'Support Tickets',
    'version': '1.0',
    'category': 'Services/Helpdesk',
    'summary': 'Professional Support Ticket Management for Odoo 19',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/helpdesk_data.xml',
        'views/helpdesk_stage_views.xml',
        'views/helpdesk_team_views.xml',
        'views/helpdesk_ticket_views.xml',
        'views/helpdesk_dashboard_views.xml',
        'views/helpdesk_menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'support_tickets/static/src/dashboard/helpdesk_dashboard.css',
            'support_tickets/static/src/dashboard/helpdesk_dashboard.xml',
            'support_tickets/static/src/dashboard/helpdesk_dashboard.js',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
