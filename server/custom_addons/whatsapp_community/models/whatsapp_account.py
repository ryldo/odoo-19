import logging
import requests
from odoo import models, fields, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)

class WhatsAppAccount(models.Model):
    _name = 'whatsapp.account'
    _inherit = ['mail.thread']
    _description = 'WhatsApp Business Account'

    name = fields.Char(required=True)
    app_id = fields.Char("App ID", required=True)
    app_secret = fields.Char("App Secret", required=True, groups="whatsapp_community.group_whatsapp_community_admin")
    account_id = fields.Char("WhatsApp Business Account ID", required=True)
    phone_number_id = fields.Char("Phone Number ID", required=True)
    access_token = fields.Char("Access Token", required=True, groups="whatsapp_community.group_whatsapp_community_admin")
    webhook_verify_token = fields.Char("Webhook Verify Token", required=True)
    
    active = fields.Boolean(default=True)
    notify_user_ids = fields.Many2many('res.users', string="Notify Users", help="Users to notify on new inbound messages.")

    def _get_api_url(self, path):
        return f"https://graph.facebook.com/v18.0/{path}"

    def _get_headers(self):
        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }

    def action_test_connection(self):
        """
        Test the WhatsApp Business API connection.
        Validates credentials by making a test API call to Meta.
        """
        self.ensure_one()
        
        try:
            # Test the connection by fetching phone number details
            url = self._get_api_url(self.phone_number_id)
            response = requests.get(url, headers=self._get_headers(), timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                phone_number = data.get('display_phone_number', 'Unknown')
                verified = data.get('verified_name', 'Not verified')
                
                return {
                    'type': 'ir.actions.client',
                    'tag': 'display_notification',
                    'params': {
                        'title': _('Connection Successful!'),
                        'message': _('Successfully connected to WhatsApp Business API.\n'
                                   'Phone: %s\n'
                                   'Verified Name: %s') % (phone_number, verified),
                        'type': 'success',
                        'sticky': False,
                    }
                }
            else:
                error_data = response.json()
                error_msg = error_data.get('error', {}).get('message', 'Unknown error')
                raise UserError(_('Connection failed: %s') % error_msg)
                
        except requests.exceptions.RequestException as e:
            _logger.error("WhatsApp connection test failed: %s", str(e))
            raise UserError(_('Connection test failed: %s\n\n'
                            'Please verify your credentials and network connection.') % str(e))

    def _download_media(self, media_id):
        """
        Descarga un archivo multimedia desde Meta usando su ID.
        Retorna (binary_data, mimetype, filename).
        """
        self.ensure_one()
        try:
            # 1. Obtener URL de descarga
            url = self._get_api_url(media_id)
            response = requests.get(url, headers=self._get_headers(), timeout=10)
            if response.status_code != 200:
                _logger.error("Error getting media URL from Meta: %s", response.text)
                return False, False, False
            
            media_data = response.json()
            download_url = media_data.get('url')
            if not download_url:
                return False, False, False

            # 2. Descargar el binario real
            # Note: Para descargar el binario, el header de auth sigue siendo necesario
            binary_response = requests.get(download_url, headers={"Authorization": f"Bearer {self.access_token}"}, timeout=20)
            if binary_response.status_code == 200:
                return binary_response.content, media_data.get('mime_type'), media_data.get('filename', 'file')
            
            _logger.error("Error downloading binary media from Meta: %s", binary_response.status_code)
        except Exception as e:
            _logger.error("WhatsApp Media Download Exception: %s", str(e))
        
        return False, False, False

