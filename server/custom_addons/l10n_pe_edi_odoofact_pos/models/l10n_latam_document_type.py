###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################

from odoo import api, fields, models

class L10nLatamDocumentType(models.Model):
    _name = 'l10n_latam.document.type'
    _inherit = ['l10n_latam.document.type', 'pos.load.mixin']

    @api.model
    def _load_pos_data_fields(self, config_id):
        return ['name','code']
