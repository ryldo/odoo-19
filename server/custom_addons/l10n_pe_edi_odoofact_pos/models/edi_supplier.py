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

class L10nPeEdiSupplier(models.Model):
    _name = 'l10n_pe_edi.supplier'
    _inherit = ['l10n_pe_edi.supplier', 'pos.load.mixin']

    @api.model
    def _load_pos_data_fields(self, config_id):
        return ['name','control_url','authorization_message','code']
