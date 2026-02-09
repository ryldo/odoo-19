# -*- coding: utf-8 -*-
import logging
from odoo import models, fields, api, _

_logger = logging.getLogger(__name__)

class MailThread(models.AbstractModel):
    _inherit = 'mail.thread'

    def _message_whatsapp_get_mobile(self):
        """
        Método auxiliar para obtener el número de móvil del registro.
        En Odoo 19 Community, tratamos de ser genéricos.
        """
        self.ensure_one()
        # Intentamos campos comunes. En v19, el manejo de recordsets es más estricto.
        for field in ['mobile', 'phone', 'x_studio_mobile']:
            if field in self._fields and self[field]:
                return self[field]
        # Si es un modelo con relación a partner (como sale.order o crm.lead)
        if 'partner_id' in self._fields and self.partner_id.mobile:
            return self.partner_id.mobile
        return False

    def message_post_whatsapp(self, body=None, template_id=None, account_id=None, **kwargs):
        """
        Envía un mensaje de WhatsApp y lo registra en el Chatter.
        Sintaxis adaptada para Odoo 19:
        - Traducido de la v18 Enterprise a Community.
        - Se utiliza recordset plano y creación directa de 'whatsapp.message'.
        """
        self.ensure_one()
        
        # 1. Obtener número de destino
        mobile = self._message_whatsapp_get_mobile()
        if not mobile:
            _logger.warning("No mobile number found for record %s of model %s", self.id, self._name)
            return False

        # 2. Obtener cuenta de WhatsApp (Prioridad: parámetro -> default)
        if not account_id:
            account_id = self.env['whatsapp.account'].search([('active', '=', True)], limit=1).id
        
        if not account_id:
            _logger.error("No active WhatsApp Account found.")
            return False

        # 3. Crear el log en whatsapp.message
        # En Enterprise esto se hace a través de múltiples modelos intermedios.
        # En Community simplificamos la arquitectura para mayor eficiencia.
        wa_message = self.env['whatsapp.message'].create({
            'mobile_number': mobile,
            'body': body,
            'wa_template_id': template_id,
            'wa_account_id': account_id,
            'res_model': self._name,
            'res_id': self.id,
            'state': 'outgoing'
        })

        # 4. Disparar el envío
        # Llamamos al método refinado en whatsapp_message.py
        wa_message._send_whatsapp_batch()
        
        return wa_message
