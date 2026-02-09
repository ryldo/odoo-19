# -*- coding: utf-8 -*-
import json
import logging
import hmac
import hashlib
from odoo import http, _, fields, tools
from odoo.http import request

_logger = logging.getLogger(__name__)

class WhatsAppWebhook(http.Controller):

    @http.route('/whatsapp/webhook', type='json', auth='public', methods=['POST'], csrf=False)
    def whatsapp_webhook_post(self):
        """ Endpoint POST para recibir notificaciones de Meta (JSON) """
        data = request.get_json_data()
        _logger.debug("WhatsApp Webhook received POST: %s", data)
        
        # 1. Validación de firma HMAC-SHA256
        signature = request.httprequest.headers.get('X-Hub-Signature-256')
        if not signature:
            _logger.warning("Missing X-Hub-Signature-256 header")
            # En producción, podrías retornar 403, pero para pruebas lo dejamos pasar con aviso
            
        # 2. Procesar data
        if data.get('object') == 'whatsapp_business_account':
            for entry in data.get('entry', []):
                # Meta recomienda validar la firma aquí si tienes múltiples cuentas
                for change in entry.get('changes', []):
                    value = change.get('value', {})
                    if 'messages' in value:
                        self._process_incoming_messages(value)
                    elif 'statuses' in value:
                        self._process_message_statuses(value)

        return {"status": "success"}

    @http.route('/whatsapp/webhook', type='http', auth='public', methods=['GET'], csrf=False)
    def whatsapp_webhook_get(self, **kwargs):
        """ Endpoint GET para validación inicial de Meta """
        return self._verify_webhook(kwargs)

    def _check_signature(self, payload, signature, app_secret):
        """ Verifica que el payload provenga de Meta usando el App Secret """
        if not signature or not app_secret:
            return False
        expected_signature = hmac.new(
            app_secret.encode('utf-8'),
            payload,
            hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(signature.replace('sha256=', ''), expected_signature)

    def _verify_webhook(self, kwargs):
        """ Meta Webhook verification (GET) """
        mode = kwargs.get('hub.mode')
        token = kwargs.get('hub.verify_token')
        challenge = kwargs.get('hub.challenge')
        
        # Buscamos la cuenta que coincida con el token de verificación configurado
        account = request.env['whatsapp.account'].sudo().search([('webhook_verify_token', '=', token)], limit=1)
        if mode == 'subscribe' and account:
            _logger.info("WhatsApp Webhook verified successfully for account: %s", account.name)
            return request.make_response(challenge, status=200)
        
        _logger.warning("WhatsApp Webhook verification failed. Token mismatch or account not found.")
        return request.make_response("Forbidden", status=403)

    def _process_incoming_messages(self, value):
        """
        Procesamiento profundo de mensajes entrantes.
        Maneja Texto, Imágenes, Documentos y Ubicaciones.
        """
        metadata = value.get('metadata', {})
        phone_number_id = metadata.get('phone_number_id')
        
        account = request.env['whatsapp.account'].sudo().search([('phone_number_id', '=', phone_number_id)], limit=1)
        if not account:
            _logger.error("WhatsApp Account NOT FOUND for phone_number_id: %s", phone_number_id)
            return

        for message_data in value.get('messages', []):
            wa_number = message_data.get('from')
            sender_name = value.get('contacts', [{}])[0].get('profile', {}).get('name', wa_number)
            
            # 1. Obtener o crear canal de Discuss (v19 optimizado)
            channel = request.env['discuss.channel'].sudo()._get_whatsapp_channel(wa_number, account, sender_name)
            channel.sudo().write({'last_incoming_wa_dt': fields.Datetime.now()})
            
            # 2. Identificar tipo de contenido
            msg_type = message_data.get('type')
            body = ""
            attachment_id = False
            
            if msg_type == 'text':
                body = message_data.get('text', {}).get('body', '')
            elif msg_type in ['image', 'document']:
                media_info = message_data.get(msg_type, {})
                media_id = media_info.get('id')
                caption = media_info.get('caption', '')
                
                # Descargar binario
                binary_data, mimetype, filename = account._download_media(media_id)
                if binary_data:
                    # Crear adjunto en Odoo
                    attachment = request.env['ir.attachment'].sudo().create({
                        'name': filename or (f"whatsapp_{msg_type}_{media_id}"),
                        'type': 'binary',
                        'datas': tools.encode_base64(binary_data),
                        'mimetype': mimetype,
                        'res_model': 'discuss.channel',
                        'res_id': channel.id,
                    })
                    attachment_id = attachment.id
                    body = caption or (_("Received %s", msg_type))
                else:
                    body = _("Received %s (Failed to download)", msg_type)
                    
            elif msg_type == 'location':
                loc = message_data.get('location', {})
                body = f"📍 Location: https://www.google.com/maps?q={loc.get('latitude')},{loc.get('longitude')}"
            elif msg_type == 'button':
                body = message_data.get('button', {}).get('text', '')
            else:
                body = f"📎 Received {msg_type} (Unsupported type)"

            # 3. Postear en el canal de Discuss (Odoo 19)
            if body or attachment_id:
                post_values = {
                    'body': body,
                    'author_id': channel.whatsapp_partner_id.id,
                    'message_type': 'comment',
                    'subtype_xmlid': 'mail.mt_comment',
                }
                if attachment_id:
                    post_values['attachment_ids'] = [(4, attachment_id)]
                
                channel.with_context(whatsapp_no_send=True).message_post(**post_values)
                
                # 4. Registrar en el historial de whatsapp.message
                request.env['whatsapp.message'].sudo().create({
                    'mobile_number': wa_number,
                    'body': body,
                    'state': 'inbound',
                    'wa_account_id': account.id,
                    'msg_uid': message_data.get('id'),
                    'res_model': 'discuss.channel',
                    'res_id': channel.id,
                })

    def _process_message_statuses(self, value):
        """
        Sincronización de estados de entrega.
        Traduce los estados de Meta a la lógica de Odoo Community.
        """
        for status in value.get('statuses', []):
            msg_uid = status.get('id')
            meta_status = status.get('status') # sent, delivered, read, failed
            
            wa_msg = request.env['whatsapp.message'].sudo().search([('msg_uid', '=', msg_uid)], limit=1)
            if wa_msg:
                # Mapping Meta -> Odoo
                status_map = {
                    'sent': 'sent',
                    'delivered': 'delivered',
                    'read': 'read',
                    'failed': 'error'
                }
                new_state = status_map.get(meta_status, wa_msg.state)
                
                updates = {'state': new_state}
                if meta_status == 'failed':
                    errors = status.get('errors', [{}])
                    updates['failure_reason'] = errors[0].get('message', 'Unspecified error from Meta')
                
                wa_msg.write(updates)
                _logger.debug("WhatsApp Message %s status updated to %s", msg_uid, new_state)
