
{
    'name': 'Custom Reports Layout',
    'version': '1.0',
    'category': 'Hidden',
    'summary': 'Report Theme for Grupo UPGRADE',
    'description': """
    Custom Report Layout for Grupo UPGRADE.
    Implements a full-page background design.
    """,
    'depends': ['web', 'base'],
    'data': [
        'views/report_templates.xml',
        'data/report_paperformat.xml',
    ],
    'assets': {},
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}
