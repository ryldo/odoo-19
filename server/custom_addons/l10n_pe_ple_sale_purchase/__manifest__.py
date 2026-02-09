###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################

{
    "name": "SIRE Ventas y Compras",
    "version": "19.0.1.0.0",
    "author": "OPeru",
    "category": "Accounting",
    "summary": "Peruvian electronic reports SIRE - Sale and Purchase",
    "description": """
    Peruvian Localization
    Peruvian electronic reports PLE:
    - PLE Sale 14.1
    - SIRE Sale 14.4
    - SIRE Purchase 8.4
    - PLE Purchase 8.1
    - PLE Purchase 8.2 Non Domiciled
    """,
    "depends": [
        "account",
        "l10n_pe_edi_catalog",
        "l10n_pe_ple_reports",
    ],
    "data": [
        "data/ple_report_type_data.xml",
        "security/ir.model.access.csv",
        "security/ple_security.xml",
        "views/account_move_views.xml",
        "views/ple_report_purchase_views.xml",
        "views/ple_report_purchase2_views.xml",
        "views/ple_report_sale_views.xml",
        "views/ple_report_rvie_views.xml",
        "views/ple_report_rce_views.xml",
    ],
    # 'application': True,
    "installable": True,
    "images": ["static/description/banner.png"],
    "license": "OPL-1",
    "price": 99.00,
    "currency": "USD",
    "sequence": 10,
    "post_init_hook": "post_init_hook",
}
