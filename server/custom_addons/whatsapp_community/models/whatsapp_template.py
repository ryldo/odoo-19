# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
import re

class WhatsAppTemplate(models.Model):
    _name = 'whatsapp.template'
    _description = 'WhatsApp Template'

    name = fields.Char(required=True)
    template_name = fields.Char("API Template Name", required=True, help="Name used in Meta Dashboard")
    wa_account_id = fields.Many2one('whatsapp.account', string="Account", required=True)
    status = fields.Selection([
        ('draft', 'Draft'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], default='draft', tracking=True)
    
    body = fields.Text(required=True)
    header_type = fields.Selection([
        ('none', 'None'),
        ('text', 'Text'),
        ('image', 'Image'),
        ('document', 'Document'),
    ], default='none')
    header_text = fields.Char("Header Text")
    
    lang_code = fields.Char("Language Code", default='en', required=True)
    model_id = fields.Many2one('ir.model', string="Model")
    model = fields.Char(related='model_id.model', store=True)
    phone_field = fields.Char("Phone Field", default='mobile')
    
    variable_ids = fields.One2many('whatsapp.template.variable', 'wa_template_id', string="Variables")

    def _render_template(self, record):
        self.ensure_one()
        components = []
        
        # Body Component
        body_params = []
        body_vars = self.variable_ids.filtered(lambda v: v.line_type == 'body')
        for var in body_vars.sorted('name'):
            val = var._get_value(record)
            body_params.append({"type": "text", "text": val})
        
        if body_params:
            components.append({
                "type": "body",
                "parameters": body_params
            })
            
        # Header Component (Text Only for now)
        if self.header_type == 'text' and self.header_text:
            header_params = []
            header_vars = self.variable_ids.filtered(lambda v: v.line_type == 'header')
            for var in header_vars.sorted('name'):
                val = var._get_value(record)
                header_params.append({"type": "text", "text": val})
            
            if header_params:
                components.append({
                    "type": "header",
                    "parameters": header_params
                })
                
        return components
