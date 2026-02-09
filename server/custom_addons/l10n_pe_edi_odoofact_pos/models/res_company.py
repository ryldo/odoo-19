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

class ResCompany(models.Model):
    _inherit = 'res.company'

    l10n_pe_district = fields.Many2one(
        'l10n_pe.res.city.district', string='District',
        related="partner_id.l10n_pe_district",)
    city_id = fields.Many2one(
        'res.city', string='City',
        related="partner_id.city_id",)
    
    @api.model
    def _load_pos_data_fields(self, config_id):
        return super()._load_pos_data_fields(config_id) + ['street','l10n_pe_edi_ose_id','l10n_pe_edi_send_invoice','l10n_pe_district','city_id']
