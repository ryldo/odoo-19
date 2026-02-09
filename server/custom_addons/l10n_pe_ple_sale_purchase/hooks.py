###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################

from odoo import SUPERUSER_ID, api
from odoo.tools import _


def _create_report_type(env):
    """This hook is used to add a PLE Report Type 'Sale' and 'Purchase' for existing companies
    when module l10n_pe_ple_sale_purchase is installed.
    """
    company_ids = (
        env["res.company"].search([]).filtered(lambda r: r.country_id.code == "PE")
    )
    for company in company_ids:
        # PLE Purchase Report 8.1 y 8.3
        env["l10n_pe.ple.report.type"].create(
            {
                "company_id": company.id,
                "name": _("PLE - Registro de Compras"),
                "opportunity_eeff_code": "00",
                "sequence": 81,
                "code_ids": [
                    (
                        4,
                        env.ref(
                            "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_080100"
                        ).id,
                    ),
                    (
                        4,
                        env.ref(
                            "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_080300"
                        ).id,
                    ),
                ],
            }
        )
        # PLE Purchase Report 8.2
        env["l10n_pe.ple.report.type"].create(
            {
                "company_id": company.id,
                "name": _("PLE - Registro de Compras - No Domiciliados"),
                "opportunity_eeff_code": "00",
                "sequence": 82,
                "code_ids": [
                    (
                        4,
                        env.ref(
                            "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_080200"
                        ).id,
                    )
                ],
            }
        )
        # PLE Sale Report
        env["l10n_pe.ple.report.type"].create(
            {
                "company_id": company.id,
                "name": _("PLE - Registro de Ventas e Ingresos"),
                "opportunity_eeff_code": "00",
                "sequence": 141,
                "code_ids": [
                    (
                        4,
                        env.ref(
                            "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_140100"
                        ).id,
                    ),
                    (
                        4,
                        env.ref(
                            "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_140200"
                        ).id,
                    ),
                ],
            }
        )

         # SIRE Sale Report
        env["l10n_pe.ple.report.type"].create(
            {
                "company_id": company.id,
                "name": _("SIRE - (RVIE) Registro de Ventas e Ingresos"),
                "opportunity_eeff_code": "00",
                "sequence": 144,
                "code_ids": [
                    (
                        4,
                        env.ref(
                            "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_140400"
                        ).id,
                    ),
                ],
            }
        )
         # SIRE Purchase Report
        env["l10n_pe.ple.report.type"].create(
            {
                "company_id": company.id,
                "name": _("SIRE - (RCE) Registro de Compras"),
                "opportunity_eeff_code": "00",
                "sequence": 84,
                "code_ids": [
                    (
                        4,
                        env.ref(
                            "l10n_pe_ple_sale_purchase.l10n_pe_ple_report_code_080400"
                        ).id,
                    ),
                ],
            }
        )


def post_init_hook(env):
    _create_report_type(env)
