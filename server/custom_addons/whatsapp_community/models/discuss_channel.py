import logging
from datetime import datetime, timedelta
from odoo import models, fields, api, _
from odoo.addons.mail.tools.discuss import Store

_logger = logging.getLogger(__name__)

class DiscussChannel(models.Model):
    _inherit = 'discuss.channel'

    channel_type = fields.Selection(selection_add=[
        ('whatsapp', 'WhatsApp')
    ], ondelete={'whatsapp': 'cascade'})
    
    whatsapp_number = fields.Char("WhatsApp Number")
    wa_account_id = fields.Many2one('whatsapp.account', string="WhatsApp Account")
    whatsapp_partner_id = fields.Many2one('res.partner', string="WhatsApp Partner")
    
    # 24h Window Logic
    last_incoming_wa_dt = fields.Datetime("Last Incoming WhatsApp Message")

    def _get_whatsapp_channel(self, whatsapp_number, wa_account, sender_name=False):
        """ Find or create a WhatsApp channel for a specific number and account. """
        channel = self.sudo().search([
            ('channel_type', '=', 'whatsapp'),
            ('whatsapp_number', '=', whatsapp_number),
            ('wa_account_id', '=', wa_account.id)
        ], limit=1)
        
        if not channel:
            # Find or create partner
            partner = self.env['res.partner'].sudo().search([
                ('mobile', '=', whatsapp_number)
            ], limit=1)
            if not partner:
                partner = self.env['res.partner'].sudo().create({
                    'name': sender_name or whatsapp_number,
                    'mobile': whatsapp_number,
                })
            
            channel = self.sudo().create({
                'name': partner.name or whatsapp_number,
                'channel_type': 'whatsapp',
                'whatsapp_number': whatsapp_number,
                'wa_account_id': wa_account.id,
                'whatsapp_partner_id': partner.id,
                'channel_partner_ids': [(4, partner.id)]
            })
            # Add responsible users
            if wa_account.notify_user_ids:
                channel.add_members(partner_ids=wa_account.notify_user_ids.partner_id.ids)
                
        return channel

    def message_post(self, **kwargs):
        """ Override to send message to WhatsApp if it's a WhatsApp channel. """
        message = super().message_post(**kwargs)
        if self.channel_type == 'whatsapp' and not kwargs.get('whatsapp_no_send'):
            if self._is_whatsapp_window_open():
                # Send as text message
                self.env['whatsapp.message'].sudo().create({
                    'mobile_number': self.whatsapp_number,
                    'body': message.body,
                    'wa_account_id': self.wa_account_id.id,
                    'res_model': 'discuss.channel',
                    'res_id': self.id,
                })._send_whatsapp_batch()
            else:
                # Window closed, logic for sending template should be triggered from UI
                # or log a notification that the message wasn't sent.
                self.message_post(
                    body=_("The 24h WhatsApp window is closed. You must send a template to restart the conversation."),
                    message_type='notification',
                    whatsapp_no_send=True
                )
        return message

    def _to_store(self, store, fields=None, **kwargs):
        super()._to_store(store, fields=fields, **kwargs)
        for channel in self:
            if channel.channel_type == 'whatsapp':
                store.add(channel, {
                    'whatsapp_number': channel.whatsapp_number,
                    'is_wa_window_open': channel._is_whatsapp_window_open(),
                })

    def _is_whatsapp_window_open(self):
        self.ensure_one()
        if not self.last_incoming_wa_dt:
            return False
        return datetime.now() - self.last_incoming_wa_dt < timedelta(hours=24)
