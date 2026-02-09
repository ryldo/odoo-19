# -*- coding: utf-8 -*-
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
    "name": "Factura electronica POS",
    "version": "19.0.1.0.0",
    "author": "OPeru",
    "summary": "Electronic invoicing for Point of sale / Odoo Peru ",
    "website": "https://www.operu.pe/facturacion-electronica",
    "depends": [
        "base",
        "l10n_latam_base",
        "l10n_pe",
        "l10n_pe_pos",
        "point_of_sale",
        "l10n_pe_edi_odoofact",
    ],
    "data": [
        "views/res_config_settings_views.xml",
    ],
    "test": [],
    "installable": True,
    "images": ["static/description/banner.png"],
    "assets": {
        "point_of_sale._assets_pos": [
            'l10n_pe_edi_odoofact_pos/static/src/**/*',
        ],
    },
    "live_test_url": "http://operu.pe/manuales",
    "license": "AGPL-3",
    "price": 119.00,
    "currency": "USD",
    "sequence": 1,
    "support": "modulos@operu.pe",
}
