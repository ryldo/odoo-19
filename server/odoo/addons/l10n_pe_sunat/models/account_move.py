from odoo import models, fields, api, _
from odoo.exceptions import UserError

class AccountMove(models.Model):
    _inherit = 'account.move'

    l10n_pe_edi_operation_type = fields.Selection([
        ('01', 'Venta Interna'),
        ('02', 'Exportación'),
        ('04', 'Venta Interna - Anticipos'),
        ('10', 'Detracciones'),
        ('20', 'Retenciones'),
    ], string='Tipo de Operación SUNAT', default='01', copy=False)

    # Detracciones
    l10n_pe_edi_has_detraction = fields.Boolean(string='Tiene Detracción', compute='_compute_l10n_pe_detraction', store=True)
    l10n_pe_edi_detraction_code = fields.Char(string='Código de Detracción', help='Ej. 037 para Otros Servicios')
    l10n_pe_edi_detraction_percent = fields.Float(string='% Detracción', default=12.0)
    l10n_pe_edi_detraction_amount = fields.Monetary(string='Monto Detracción', compute='_compute_l10n_pe_detraction_amount', store=True)

    # QR y Hash
    l10n_pe_edi_hash = fields.Char(string='Hash XML', copy=False, readonly=True)
    l10n_pe_edi_qr_code = fields.Char(string='Contenido QR', copy=False, readonly=True)
    l10n_pe_edi_is_einvoice = fields.Boolean(string='Es Facturación Electrónica', compute='_compute_l10n_pe_edi_is_einvoice', store=True)

    @api.depends('invoice_line_ids', 'l10n_pe_edi_operation_type')
    def _compute_l10n_pe_detraction(self):
        for move in self:
            move.l10n_pe_edi_has_detraction = move.l10n_pe_edi_operation_type == '10'

    @api.depends('amount_total', 'l10n_pe_edi_detraction_percent', 'l10n_pe_edi_has_detraction')
    def _compute_l10n_pe_detraction_amount(self):
        for move in self:
            if move.l10n_pe_edi_has_detraction:
                move.l10n_pe_edi_detraction_amount = move.amount_total * (move.l10n_pe_edi_detraction_percent / 100.0)
            else:
                move.l10n_pe_edi_detraction_amount = 0.0

    @api.depends('journal_id', 'move_type', 'company_id')
    def _compute_l10n_pe_edi_is_einvoice(self):
        for move in self:
            move.l10n_pe_edi_is_einvoice = (
                move.company_id.country_id.code == 'PE' and
                move.move_type in ('out_invoice', 'out_refund') and
                move.journal_id.type == 'sale'
            )

    def action_post(self):
        # Aqui se dispararia la logica de envio a la SUNAT o OSE
        res = super(AccountMove, self).action_post()
        for move in self:
            if move.l10n_pe_edi_is_einvoice:
                move._l10n_pe_edi_sign_and_send()
            
            # Actualizar antiguedad del producto si es una venta
            if move.move_type == 'out_invoice' and move.state == 'posted':
                for line in move.invoice_line_ids:
                    if line.product_id:
                        line.product_id.product_tmpl_id.last_sale_date = move.invoice_date or fields.Date.today()
        return res

    def _l10n_pe_edi_sign_and_send(self):
        """Metodo placeholder para la logica de firma y envio XML"""
        # Aqui implementariamos el UBL 2.1
        pass

    def action_export_sire_sales(self):
        """Generar archivo para el SIRE de Ventas (Formato pipe-separated)"""
        sire_content = ""
        for move in self:
            if move.move_type != 'out_invoice': continue
            
            # Formato simplificado SIRE: RUC|Nombre|TipoDoc|Serie|Numero|Fecha|Base|IGV|Total
            line = [
                move.company_id.vat or '',
                move.company_id.name or '',
                move.l10n_latam_document_type_id.code or '01',
                (move.name or '').split('-')[0] if '-' in (move.name or '') else 'F001',
                (move.name or '').split('-')[1] if '-' in (move.name or '') else '00000001',
                move.invoice_date.strftime('%d/%m/%Y') if move.invoice_date else '',
                str(move.amount_untaxed),
                str(move.amount_tax),
                str(move.amount_total),
                '|'
            ]
            sire_content += "|".join(line) + "\r\n"
        
        # Odoo logic to return a download file
        import base64
        attachment = self.env['ir.attachment'].create({
            'name': 'SIRE_VENTAS.txt',
            'type': 'binary',
            'datas': base64.b64encode(sire_content.encode('utf-8')),
            'mimetype': 'text/plain',
        })
        return {
            'type': 'ir.actions.act_url',
            'url': '/web/content/%s?download=true' % attachment.id,
            'target': 'self',
        }
