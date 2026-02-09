# -*- coding: utf-8 -*-
from odoo import models, fields, api, _

class WhatsAppComposer(models.TransientModel):
    _name = 'whatsapp.composer'
    _description = 'WhatsApp Composer'

    def _get_default_wa_account(self):
        account = self.env['whatsapp.account'].search([('active', '=', True)], limit=1)
        return account.id if account else False

    wa_account_id = fields.Many2one('whatsapp.account', string="Account", required=True, default=_get_default_wa_account)
    wa_template_id = fields.Many2one('whatsapp.template', string="Template")
    
    res_model = fields.Char("Resource Model", required=True)
    res_id = fields.Many2oneReference("Resource ID", model_field="res_model", required=True)
    
    mobile_number = fields.Char("Mobile Number", required=True)
    body = fields.Text("Message")

    @api.onchange('wa_template_id')
    def _onchange_wa_template_id(self):
        if self.wa_template_id:
            record = self.env[self.res_model].browse(self.res_id)
            # Preview logic (simplified)
            self.body = self.wa_template_id.body

    def action_send_whatsapp(self):
        self.ensure_one()
        if not self.wa_account_id or not self.wa_account_id.exists():
            # Fallback dinámico si por alguna razón el ID 1 quedó pegado en el context
            account = self.env['whatsapp.account'].search([('active', '=', True)], limit=1)
            if not account:
                raise models.ValidationError("Debe configurar una cuenta de WhatsApp en Ajustes antes de enviar mensajes.")
            self.wa_account_id = account.id

        wa_message = self.env['whatsapp.message'].create({
            'mobile_number': self.mobile_number,
            'body': self.body,
            'wa_account_id': self.wa_account_id.id,
            'wa_template_id': self.wa_template_id.id,
            'res_model': self.res_model,
            'res_id': self.res_id,
        })
        wa_message._send_whatsapp_batch()
        return {'type': 'ir.actions.act_window_close'}
