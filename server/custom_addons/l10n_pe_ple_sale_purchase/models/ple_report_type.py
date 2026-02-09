###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################


from odoo import models


class PleReportType(models.Model):
    _inherit = "l10n_pe.ple.report.type"

    # -------------------------------------------------------------------------
    # DASHBOARD METHODS
    # -------------------------------------------------------------------------

    # Capture de action for the report
    def _get_action_report(self):
        action = super(PleReportType, self)._get_action_report()
        if any(code.name in ["8.1", "8.3"] for code in self.code_ids):
            action = self.env["ir.actions.actions"]._for_xml_id(
                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_purchase_action"
            )
        if any(code.name in ["8.2"] for code in self.code_ids):
            action = self.env["ir.actions.actions"]._for_xml_id(
                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_purchase2_action"
            )
        if any(code.name in ["8.4"] for code in self.code_ids):
            action = self.env["ir.actions.actions"]._for_xml_id(
                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_rce_action"
            )
        if any(code.name in ["14.1", "14.2"] for code in self.code_ids):
            action = self.env["ir.actions.actions"]._for_xml_id(
                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_sale_action"
            )
        if any(code.name in ["14.4"] for code in self.code_ids):
            action = self.env["ir.actions.actions"]._for_xml_id(
                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_rvie_action"
            )
        return action
