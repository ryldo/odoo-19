# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class WhatsAppTemplateVariable(models.Model):
    _name = 'whatsapp.template.variable'
    _description = 'WhatsApp Template Variable'
    _order = 'name, id'

    name = fields.Char(string="Placeholder", required=True, help="e.g. {{1}}, {{2}}")
    wa_template_id = fields.Many2one('whatsapp.template', required=True, ondelete='cascade')
    model = fields.Char(string="Model Name", related='wa_template_id.model')

    line_type = fields.Selection([
        ('header', 'Header'),
        ('body', 'Body'),
        ('button', 'Button')], string="Location", default='body', required=True)
        
    field_type = fields.Selection([
        ('field', 'Field of Model'),
        ('free_text', 'Free Text'),
        ('user_name', 'User Name'),
        ('user_mobile', 'User Mobile')], string="Type", default='field', required=True)
        
    field_name = fields.Char(string="Field Path", help="Technical name of the field, e.g. partner_id.name")
    demo_value = fields.Char(string="Sample Value", help="Used for Meta template registration and previews")

    @api.constrains('name', 'line_type', 'wa_template_id')
    def _check_name_format(self):
        for var in self:
            if not var.name.startswith('{{') or not var.name.endswith('}}'):
                raise ValidationError(_("Variable name must be in format {{number}}, e.g. {{1}}"))

    def _get_value(self, record):
        self.ensure_one()
        if self.field_type == 'user_name':
            return self.env.user.name
        elif self.field_type == 'user_mobile':
            return self.env.user.mobile or ''
        elif self.field_type == 'field' and self.field_name:
            try:
                # Basic path traversal
                value = record
                field_def = False
                for part in self.field_name.split('.'):
                    field_def = value._fields.get(part)
                    value = value[part]
                
                if not value:
                    return self.demo_value or ''
                
                # Inteligencia de formateo Odoo 19
                if field_def:
                    if field_def.type == 'monetary':
                        # Formateo de moneda (ej: $1,200.00)
                        currency = record.currency_id if 'currency_id' in record._fields else False
                        if currency:
                            return f"{currency.symbol}{value:,.2f}"
                        return f"{value:,.2f}"
                    elif field_def.type in ['date', 'datetime']:
                        # Formateo de fecha según idioma del usuario
                        lang = self.env.context.get('lang') or 'en_US'
                        return tools.format_date(self.env, value, lang_code=lang)
                
                return str(value)
            except Exception as e:
                _logger.error("Error rendering variable %s: %s", self.name, str(e))
                return self.demo_value or ''
        return self.demo_value or ''
