###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################

from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    pos_l10n_pe_edi_send_invoice = fields.Boolean(
        related="pos_config_id.l10n_pe_edi_send_invoice", readonly=False
    )
    pos_invoice_journal_ids = fields.Many2many(
        related="pos_config_id.invoice_journal_ids", readonly=False
    )
    pos_auto_check_invoice = fields.Boolean(
        related="pos_config_id.auto_check_invoice", readonly=False
    )
