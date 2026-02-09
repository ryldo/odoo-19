###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################

import re

from odoo import fields, models, api
from odoo.tools import _
from odoo.tools.float_utils import float_round


class AccountMove(models.Model):
    _inherit = "account.move"

    # ==== Detraction fields ====
    l10n_pe_edi_detraction_payment_date = fields.Date(
        string="Detraction payment Date", help="Date of the Detraction payment"
    )
    l10n_pe_edi_detraction_payment_number = fields.Char(
        string="Detraction payment Number", help="Number of the Detraction payment"
    )
    l10n_pe_edi_purchase_invoice_clasification_id = fields.Many2one(
        "l10n_pe_edi.table.30",
        string="Purchase Invoice Clasification",
        help="Depends of the Table 30",
    )
    # ==== Non-Domiciled fields ====
    l10n_pe_edi_dua_year = fields.Char(string="DUA Year", size=4)
    l10n_pe_edi_dua_dependency = fields.Char(string="DUA Dependency", size=3, help="Code of the Customs Agency (Catalog 11)")
    l10n_pe_edi_support_invoice_id = fields.Many2one(
        "account.move", string="Support Invoice"
    )
    l10n_pe_edi_resident_relation_id = fields.Many2one(
        "l10n_pe_edi.table.27", string="Relation Between Partner and Resident"
    )
    l10n_pe_edi_agreement_to_avoid_double_taxation_id = fields.Many2one(
        "l10n_pe_edi.table.25", string="Agreements to avoid double taxation"
    )
    l10n_pe_edi_exemption_applied_id = fields.Many2one(
        "l10n_pe_edi.table.33", string="Exemption applied"
    )
    l10n_pe_edi_rent_type_id = fields.Many2one(
        "l10n_pe_edi.table.31", string="Rent type"
    )
    l10n_pe_edi_modality_service_id = fields.Many2one(
        "l10n_pe_edi.table.32",
        string="Modality of the service provided by the non-domiciled",
    )
    # ==== Origin Documents ====
    l10n_pe_edi_origin_move_id = fields.Many2one(
        comodel_name="account.move",
        string="Origin Move",
        compute="_compute_origin_move",
        readonly=True,
        # states={"draft": [("readonly", False)]},
        store=True,
    )
    l10n_pe_edi_origin_move_type = fields.Selection(
        selection=[("1", "Invoice"), ("2", "Ticket")],
        string="Origin Move Type",
        compute="_compute_origin_move_data",
        readonly=True,
        # states={"draft": [("readonly", False)]},
        store=True,
    )
    l10n_pe_edi_origin_move_serie = fields.Char(
        string="Origin Move Serie",
        compute="_compute_origin_move_data",
        readonly=True,
        # states={"draft": [("readonly", False)]},
        store=True,
    )
    l10n_pe_edi_origin_move_number = fields.Integer(
        string="Origin Move Number",
        compute="_compute_origin_move_data",
        readonly=True,
        # states={"draft": [("readonly", False)]},
        store=True,
    )
    l10n_pe_edi_origin_move_date = fields.Date(
        string="Origin Move Date",
        compute="_compute_origin_move_data",
        readonly=True,
        # states={"draft": [("readonly", False)]},
        store=True,
    )

    # -------------------------------------------------------------------------
    # COMPUTES
    # -------------------------------------------------------------------------

    @api.depends("reversed_entry_id", "debit_origin_id")
    def _compute_origin_move(self):
        for rec in self:
            rec.l10n_pe_edi_origin_move_id = (
                rec.debit_origin_id or rec.reversed_entry_id
            )
    
    @api.depends("l10n_pe_edi_origin_move_id")
    def _compute_origin_move_data(self):
        for rec in self:
            rec.l10n_pe_edi_origin_move_type = (
                rec.l10n_pe_edi_origin_move_id
                and (rec.l10n_pe_edi_origin_move_id.name[0] == "F" and "1" or "2")
                or False
            )
            rec.l10n_pe_edi_origin_move_serie = (
                rec.l10n_pe_edi_origin_move_id
                and str(rec.l10n_pe_edi_origin_move_id.sequence_prefix)[0:4]
                or False
            )
            rec.l10n_pe_edi_origin_move_number = (
                rec.l10n_pe_edi_origin_move_id
                and rec.l10n_pe_edi_origin_move_id.sequence_number
                or 0
            )
            rec.l10n_pe_edi_origin_move_date = (
                rec.l10n_pe_edi_origin_move_id
                and rec.l10n_pe_edi_origin_move_id.invoice_date
                or False
            )

    # -------------------------------------------------------------------------
    # PLE METHODS
    # -------------------------------------------------------------------------

    def _get_country_code(self):
        self.ensure_one()
        country_code = (
            self.partner_id.country_id
            and (
                self.partner_id.country_id.l10n_pe_reports_country_residence_id
                and self.partner_id.country_id.l10n_pe_reports_country_residence_id.code
                or ""
            )
            or ""
        )
        return country_code

    def _get_company_country_code(self):
        self.ensure_one()
        company_country_code = (
            self.company_id.country_id
            and (
                self.company_id.country_id.l10n_pe_reports_country_residence_id
                and self.company_id.country_id.l10n_pe_reports_country_residence_id.code
                or ""
            )
            or ""
        )
        return company_country_code

    def _get_currency_rate(self):
        self.ensure_one()
        currency_rate = 1
        origin_document = self.debit_origin_id or self.reversed_entry_id
        if self.invoice_currency_rate != 0.0 and not origin_document:
            currency_rate = 1 / self.invoice_currency_rate
        if origin_document:
            currency_rate = origin_document.invoice_currency_rate != 0.0 and 1 / origin_document.invoice_currency_rate or 1.0
        return currency_rate

    def _get_sign(self):
        if self.move_type == "entry" or self.is_outbound():
            sign = 1
        if self.move_type in ["in_refund", "out_refund"]:
            sign = -1
        else:
            sign = 1
        return sign

    def _get_partner_document_type(self):
        partner_document_type = False
        if self.state != "cancel":
            partner_document_type = (
                self.partner_id.commercial_partner_id.l10n_latam_identification_type_id
                and self.partner_id.commercial_partner_id.l10n_latam_identification_type_id.l10n_pe_vat_code
                or ""
            )
        return partner_document_type

    def _get_partner_document_number(self):
        partner_document_number = False
        if self.state != "cancel":
            partner_document_number = (
                self.partner_id.commercial_partner_id.vat
                and self.partner_id.commercial_partner_id.vat
                or ""
            )
        return partner_document_number

    def _get_partner_name(self):
        partner_name = (
            self.partner_id.commercial_partner_id.name
            or self.partner_id.commercial_partner_id.name
        )
        if self.state == "cancel" and self.move_type in [
            "out_invoice",
            "out_refund",
            "out_receipt",
        ]:
            partner_name = False
        return partner_name

    def _get_amount_total_signed(self):
        """Get the Amount Total"""
        sign = self._get_sign()
        amount_total_signed = self.amount_total_signed
        if self.state == "cancel" and self.move_type in [
            "out_invoice",
            "out_refund",
            "out_receipt",
        ]:
            amount_total_signed = 0.00
        return abs(amount_total_signed) * sign

    # def _get_amount_exportation(self):
    #     """Get the Amount exportation"""
    #     sign = self._get_sign()
    #     amount_exportation = sum(
    #         [
    #             x.debit - x.credit
    #             for x in self.line_ids
    #             if any(tax.l10n_pe_edi_tax_code in ["9995"] for tax in x.tax_ids)
    #         ]
    #     )
    #     if self.state == "cancel" and self.move_type in [
    #         "out_invoice",
    #         "out_refund",
    #         "out_receipt",
    #     ]:
    #         amount_exportation = 0.0
    #     return abs(amount_exportation) * sign

    def _get_amount_tax_base(self, tax_code=False):
        """Get the Amount Tax by Group: IGV, ISC, EXO, INA, ICBPER and OTROS"""
        if not tax_code:
            return 0.0
        sign = self._get_sign()
        amount = sum(
            [
                x.debit - x.credit
                for x in self.line_ids
                if any(tax.l10n_pe_edi_tax_code in [tax_code] for tax in x.tax_ids)
            ]
        )
        if self.state == "cancel" and self.move_type in [
                "out_invoice",
                "out_refund",
                "out_receipt",
            ]:
            amount = 0.0
        return abs(amount) * sign

    def _get_amount_base(self):
        """Get the Amount Affected by IGV"""
        sign = self._get_sign()
        total_untaxed = sum(
            line.balance
            for line in self.line_ids
            if any(tax.l10n_pe_edi_tax_code == "1000" for tax in line.tax_ids)
        )

        if self.state == "cancel" and self.move_type in [
            "out_invoice",
            "out_refund",
            "out_receipt",
        ]:
            total_untaxed = 0.0

        return abs(total_untaxed) * sign

    def _get_amount_discount(self):
        """Get the Amount Affected by IGV"""
        amount_discount = 0.00
        if self.state != "cancel":
            # Discount by amount Affected by IGV
            for line in self.line_ids:
                if any(tax.l10n_pe_edi_tax_code in ["1000"] for tax in line.tax_ids):
                    # If the amount is negative, is considerated as global discount
                    amount_discount += line.price_subtotal < 0 and line.balance or 0.0
                    # If the product is not free, it calculates the amount discount
                    amount_discount += line._get_amount_discount()
            return amount_discount

    def _get_amount_tax(self):
        """Get the Amount Tax by Group: IGV, ISC, EXO, INA, ICBPER and OTROS"""
        self.ensure_one()
        sign = self._get_sign()
        amount_free = 0.0
        amount_exonerated = 0.0
        amount_unaffected = 0.0
        amount_igv = 0.0
        amount_isc = 0.0
        amount_icbper = 0.0
        for line in self.line_ids.filtered(lambda x: x.display_type == "product"):
            if any(
                tax.l10n_pe_edi_tax_code in ["9996"] for tax in line.tax_ids
            ):
                amount_free += line.l10n_pe_edi_amount_free
            elif any(
                tax.l10n_pe_edi_tax_code in ["9997"] for tax in line.tax_ids
            ):
                amount_exonerated += line.price_subtotal
            elif any(
                tax.l10n_pe_edi_tax_code in ["9998"] for tax in line.tax_ids
            ):
                amount_unaffected += line.price_subtotal
        for line in self.line_ids.filtered(lambda x: x.display_type == "tax"):
            if line.tax_group_id.name == "IGV":
                # amount_igv += line.amount_currency
                amount_igv += line.credit - line.debit
            if line.tax_group_id.name == "ISC":
                amount_isc += line.credit - line.debit
            if line.tax_group_id.name == "ICBPER":
                amount_icbper += line.credit - line.debit
        if self.state == "cancel" and self.move_type in [
            "out_invoice",
            "out_refund",
            "out_receipt",
        ]:
            amount_free = 0.0
            amount_exonerated = 0.0
            amount_unaffected = 0.0
            amount_igv = 0.0
            amount_isc = 0.0
            amount_icbper = 0.0
        values = {
            "amount_free" : amount_free,
            "amount_exonerated" : amount_exonerated,
            "amount_unaffected" : amount_unaffected,
            "amount_igv" : amount_igv,
            "amount_icbper" : sign * amount_icbper,
        }
        return values

    def _check_correlative_sintax(self, name):
        regex = r"^[A-Z][A-Z0-9]{3}[\-][0-9]{1,8}$"
        return re.match(regex, name)

    def _get_serie_number(self, name):
        is_valid = self._check_correlative_sintax(name)
        serie = ""
        number = ""
        if is_valid:
            name_split = name.split("-")
            serie = name_split[0]
            number = int(name_split[1])
        return serie, number

    def _get_reversed_entry(self):
        reversal_type = self.l10n_pe_edi_origin_move_type == "1" and "01" or "03"
        reversal_serie = self.l10n_pe_edi_origin_move_serie or ""
        reversal_number = self.l10n_pe_edi_origin_move_number or ""
        reversal_date = self.l10n_pe_edi_origin_move_date or ""
        return reversal_type, reversal_serie, reversal_number, reversal_date

    def _get_agreement_double_tax_code(self):
        self.ensure_one()
        agree_code = (
            self.l10n_pe_edi_agreement_to_avoid_double_taxation_id
            and self.l10n_pe_edi_agreement_to_avoid_double_taxation_id.code
            or ""
        )
        return agree_code

    def _get_rent_type_code(self):
        self.ensure_one()
        rent_type_code = (
            self.l10n_pe_edi_rent_type_id and self.l10n_pe_edi_rent_type_id.code or ""
        )
        return rent_type_code

    def _get_resident_relation_code(self):
        self.ensure_one()
        relation_code = (
            self.l10n_pe_edi_resident_relation_id
            and self.l10n_pe_edi_resident_relation_id.code
            or ""
        )
        return relation_code

    def _get_exemption_applied_code(self):
        self.ensure_one()
        exemption_applied_code = (
            self.l10n_pe_edi_exemption_applied_id
            and self.l10n_pe_edi_exemption_applied_id.code
            or ""
        )
        return exemption_applied_code

    def _get_modality_service_code(self):
        self.ensure_one()
        modality_service_code = (
            self.l10n_pe_edi_modality_service_id
            and self.l10n_pe_edi_modality_service_id.code
            or ""
        )
        return modality_service_code


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    cuo_sequence = fields.Integer(string="CUO sequence")

    def _get_amount_base(self):
        """Return the amount base from X (100 - Y)/100 = Z
        X: Base amount, Y: Discount, Z: Balance
        FORMULA:  X = Z*100/(100-Y)"""
        self.ensure_one()
        amount_base = self.balance * 100 / (100 - self.discount)
        return amount_base

    def _get_amount_discount(self):
        """Return the amount discount from X - X*Y/100 = Z
        X: Base amount, Y: Discount, Z: Balance
        FORMULA: X*Y/100 = X-Z"""
        self.ensure_one()
        amount_discount = self._get_amount_base() - self.balance
        return amount_discount
