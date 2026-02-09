from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    l10n_pe_district = fields.Many2one('l10n_pe.res.city.district', string='Distrito', ondelete='restrict')
    
    # SUNAT Catalogo 06
    l10n_latam_identification_type_id = fields.Many2one(
        'l10n_latam.identification.type', 
        string='Tipo de Documento SUNAT',
        help='Tipo de documento de identidad segun catalogo 06 de la SUNAT'
    )

    @api.onchange('l10n_pe_district')
    def _onchange_l10n_pe_district(self):
        if self.l10n_pe_district:
            self.city_id = self.l10n_pe_district.city_id
            self.city = self.l10n_pe_district.city_id.name
            self.zip = self.l10n_pe_district.code
            self.state_id = self.l10n_pe_district.city_id.state_id
