from odoo import models, fields

class ResCompany(models.Model):
    _inherit = 'res.company'

    l10n_pe_edi_certificate_id = fields.Many2one('l10n_pe_sunat.certificate', string='Certificado Digital')
    l10n_pe_edi_ose_url = fields.Char(string='URL del OSE/SUNAT', default='https://e-beta.sunat.gob.pe/ol-ti-itcpfegem-beta/billService')
    l10n_pe_edi_sol_user = fields.Char(string='Usuario SOL')
    l10n_pe_edi_sol_password = fields.Char(string='Clave SOL')

class L10nPeSunatCertificate(models.Model):
    _name = 'l10n_pe_sunat.certificate'
    _description = 'Certificado Digital SUNAT'

    name = fields.Char(string='Nombre', required=True)
    certificate_file = fields.Binary(string='Archivo (.pfx / .p12)', required=True)
    password = fields.Char(string='Contraseña del Certificado', required=True)
    date_start = fields.Date(string='Fecha Inicio')
    date_end = fields.Date(string='Fecha Expiración')
    active = fields.Boolean(default=True)
