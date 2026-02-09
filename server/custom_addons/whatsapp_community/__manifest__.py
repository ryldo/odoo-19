# -*- coding: utf-8 -*-
{
    'name': 'WhatsApp Community',
    'version': '1.0',
    'category': 'Marketing/WhatsApp',
    'summary': 'WhatsApp integration for Odoo Community 19',
    'description': """
        This module provides WhatsApp integration for Odoo Community using the Meta Graph API directly.
        Features:
        - Meta Business Account configuration.
        - Direct Webhook integration.
        - Support for WhatsApp Templates.
        - Discussion Channels integration.
    """,
    'author': 'Antigravity / Meditech',
    'website': 'https://www.meditech.com.pe',
    'depends': [
        'mail',
        'phone_validation',
    ],
    'data': [
        'security/whatsapp_security.xml',
        'security/ir.model.access.csv',
        'views/whatsapp_message_views.xml',
        'views/whatsapp_account_views.xml',
        'views/whatsapp_template_views.xml',
        'views/discuss_channel_views.xml',
        'views/whatsapp_composer_views.xml',
        'views/whatsapp_menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'whatsapp_community/static/src/chatter/**/*.js',
            'whatsapp_community/static/src/chatter/**/*.xml',
            'whatsapp_community/static/src/dashboard/**/*.js',
            'whatsapp_community/static/src/dashboard/**/*.xml',
            'whatsapp_community/static/src/dashboard/**/*.scss',
        ],
    },
    'license': 'LGPL-3',
    'installable': True,
    'application': True,
}
