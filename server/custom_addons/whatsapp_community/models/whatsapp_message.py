# -*- coding: utf-8 -*-
import logging
import requests
from odoo import models, fields, api, _, tools
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)

class WhatsAppMessage(models.Model):
    """
    Modelo principal para la gestión de mensajes de WhatsApp en Odoo 19 Community.
    Este modelo reemplaza la funcionalidad Enterprise al comunicarse directamente con 
    la API de Meta Graph utilizando la librería 'requests', omitiendo el proxy IAP.
    """
    _name = 'whatsapp.message'
    _description = 'WhatsApp Message'
    _inherit = ['mail.thread'] # Permite que el mensaje en sí tenga seguimiento si es necesario
    _order = 'create_date desc'

    mobile_number = fields.Char("Mobile Number", required=True, index=True)
    body = fields.Text("Body", help="Contenido del mensaje enviado o recibido.")
    state = fields.Selection([
        ('outgoing', 'Outgoing'),
        ('sent', 'Sent'),
        ('delivered', 'Delivered'),
        ('read', 'Read'),
        ('error', 'Error'),
        ('inbound', 'Inbound'),
    ], default='outgoing', tracking=True, index=True)
    
    msg_uid = fields.Char("Meta Message ID", index=True, help="ID único retornado por la API de Meta.")
    wa_account_id = fields.Many2one('whatsapp.account', string="WhatsApp Account", required=True, ondelete='cascade')
    wa_template_id = fields.Many2one('whatsapp.template', string="Template", help="Plantilla utilizada (si aplica).")
    failure_reason = fields.Char("Failure Reason", readonly=True)
    
    # Relación con el documento de origen (Chatter)
    res_model = fields.Char("Resource Model", index=True)
    res_id = fields.Many2oneReference("Resource ID", model_field="res_model", index=True)

    def action_send_whatsapp(self):
        """ Método expuesto para envío manual desde la interfaz. """
        return self._send_whatsapp_batch()

    def _send_whatsapp_batch(self):
        """
        Lógica de envío optimizada para Odoo 19 utilizando recordsets.
        Se eliminan las llamadas a servicios IAP de Enterprise por llamadas directas.
        """
        # Filtrado eficiente de mensajes pendientes
        messages_to_send = self.filtered(lambda m: m.state == 'outgoing')
        if not messages_to_send:
            return False

        for message in messages_to_send:
            try:
                # Obtenemos la cuenta y validamos token
                account = message.wa_account_id
                url = f"https://graph.facebook.com/v18.0/{account.phone_number_id}/messages"
                headers = {
                    "Authorization": f"Bearer {account.access_token}",
                    "Content-Type": "application/json"
                }

                payload = {
                    "messaging_product": "whatsapp",
                    "recipient_type": "individual",
                    "to": message.mobile_number,
                }

                # Lógica de Cambio (Enterprise -> Community):
                # En Enterprise, el 'composer' construye el JSON encriptado.
                # En Community, construimos el payload plano directamente aquí.
                if message.wa_template_id:
                    # Preparación de componentes de plantilla
                    record = self.env[message.res_model].browse(message.res_id) if message.res_model else False
                    components = message.wa_template_id._render_template(record)
                    payload.update({
                        "type": "template",
                        "template": {
                            "name": message.wa_template_id.template_name,
                            "language": {"code": message.wa_template_id.lang_code},
                            "components": components
                        }
                    })
                    _logger.info("Sending WhatsApp Template: %s to %s", message.wa_template_id.template_name, message.mobile_number)
                else:
                    # Mensaje de texto simple (ventana de 24h abierta)
                    payload.update({
                        "type": "text",
                        "text": {"body": message.body}
                    })
                    _logger.info("Sending WhatsApp Text to %s", message.mobile_number)

                # Ejecución de la petición (Requests reemplaza a IAP)
                response = requests.post(url, json=payload, headers=headers, timeout=15)
                res_data = response.json()

                if response.status_code == 200 and res_data.get('messages'):
                    # Éxito: Meta retorna una lista de mensajes con sus IDs
                    meta_id = res_data['messages'][0].get('id')
                    message.write({
                        'state': 'sent',
                        'msg_uid': meta_id,
                        'failure_reason': False
                    })
                    # Notificamos al Chatter origen si existe
                    message._log_to_chatter()
                else:
                    # Error retornado por Meta
                    error_msg = res_data.get('error', {}).get('message', 'Unknown Error')
                    message.write({
                        'state': 'error',
                        'failure_reason': error_msg
                    })
            except Exception as e:
                _logger.error("WhatsApp Send Error: %s", str(e))
                message.write({
                    'state': 'error',
                    'failure_reason': str(e)
                })
        return True

    def _log_to_chatter(self):
        """
        Integra el estado del mensaje de WhatsApp de vuelta al Chatter del objeto relacionado.
        Utiliza el sistema de mensajería estándar de Odoo 19.
        """
        self.ensure_one()
        if not (self.res_model and self.res_id):
            return
        
        target_record = self.env[self.res_model].browse(self.res_id)
        if hasattr(target_record, 'message_post'):
            body = _("WhatsApp Message Sent: %s", self.body or (self.wa_template_id and self.wa_template_id.name))
            target_record.message_post(
                body=body,
                message_type='notification',
                subtype_xmlid='mail.mt_note'
            )

    def action_open_document(self):
        """ Opens the related document (res_model, res_id) from the message view. """
        self.ensure_one()
        if not self.res_model or not self.res_id:
            return False
        return {
            'type': 'ir.actions.act_window',
            'res_model': self.res_model,
            'res_id': self.res_id,
            'view_mode': 'form',
            'target': 'current',
        }
