###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################

import logging

from odoo import api, models
from odoo.tools import _

_logger = logging.getLogger(__name__)


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    @api.model
    def generate_ple_report_type(self, company):
        """
        This method is used for creating PLE report types.
        :param company_id: company to generate PLE report type for.
        :returns: True
        """
        if company.country_id.code == "PE":
            # PLE Purchase Report 8.1 y 8.3
            self.env["l10n_pe.ple.report.type"].create(
                {
                    "company_id": company.id,
                    "name": _("Registro de Compras"),
                    "opportunity_eeff_code": "00",
                    "sequence": 81,
                    "code_ids": [
                        (
                            4,
                            self.env.ref(
                                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_080100"
                            ).id,
                        ),
                        (
                            4,
                            self.env.ref(
                                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_080300"
                            ).id,
                        ),
                    ],
                }
            )
            # PLE Purchase Report 8.2
            self.env["l10n_pe.ple.report.type"].create(
                {
                    "company_id": company.id,
                    "name": _("Registro de Compras - No Domiciliados"),
                    "opportunity_eeff_code": "00",
                    "sequence": 82,
                    "code_ids": [
                        (
                            4,
                            self.env.ref(
                                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_080200"
                            ).id,
                        )
                    ],
                }
            )
            # PLE Sale Report 14.1 y 14.2
            self.env["l10n_pe.ple.report.type"].create(
                {
                    "company_id": company.id,
                    "name": _("Registro de Ventas e Ingresos"),
                    "opportunity_eeff_code": "00",
                    "sequence": 141,
                    "code_ids": [
                        (
                            4,
                            self.env.ref(
                                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_140100"
                            ).id,
                        ),
                        (
                            4,
                            self.env.ref(
                                "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_140200"
                            ).id,
                        ),
                    ],
                }
            )
        return True

    def _load_template(
        self, company, code_digits=None, account_ref=None, taxes_ref=None
    ):
        """Generate all the objects from the templates"""
        # Create Shop - Only done for root chart template
        if not self.parent_id:
            self.generate_ple_report_type(company)

        account_ref, taxes_ref = super(AccountChartTemplate, self)._load_template(
            company, code_digits, account_ref, taxes_ref
        )

        return account_ref, taxes_ref
