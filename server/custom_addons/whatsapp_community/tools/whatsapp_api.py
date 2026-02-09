# -*- coding: utf-8 -*-
import requests
import logging

_logger = logging.getLogger(__name__)

class WhatsAppApi:
    def __init__(self, account):
        self.account = account
        self.base_url = f"https://graph.facebook.com/v18.0/{account.phone_number_id}"
        self.headers = {
            'Authorization': f'Bearer {account.access_token}',
            'Content-Type': 'application/json',
        }

    def _send_request(self, endpoint, method='POST', data=None):
        url = f"https://graph.facebook.com/v18.0/{endpoint}"
        try:
            response = requests.request(method, url, json=data, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            _logger.error("WhatsApp API Error: %s", e)
            return {'error': str(e)}

    def send_text_message(self, number, text):
        data = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": number,
            "type": "text",
            "text": {"body": text}
        }
        return self._send_request(f"{self.account.phone_number_id}/messages", data=data)

    def send_template_message(self, number, template_name, lang_code, components=None):
        data = {
            "messaging_product": "whatsapp",
            "to": number,
            "type": "template",
            "template": {
                "name": template_name,
                "language": {"code": lang_code},
                "components": components or []
            }
        }
        return self._send_request(f"{self.account.phone_number_id}/messages", data=data)
