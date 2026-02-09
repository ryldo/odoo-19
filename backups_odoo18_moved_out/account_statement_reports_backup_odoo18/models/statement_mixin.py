# -*- coding: utf-8 -*-
from odoo import models, fields
from datetime import timedelta


class StatementMixin(models.AbstractModel):
    _name = "statement.mixin"
    _description = "Common Statement Logic"

    # ------------------------------------------------------
    # OPENING BALANCE
    # ------------------------------------------------------
    def _get_opening_balance(self, account_type, date_from):
        """Compute balance before the chosen start date."""
        if not date_from:
            return 0.0

        aml = self.env["account.move.line"].search([
            # ("partner_id", "=", partner.id),
            ("account_id.account_type", "=", account_type),
            ("parent_state", "=", "posted"),
            ("date", "<", date_from),
        ])

        return sum((l.debit or 0.0) - (l.credit or 0.0) for l in aml)

    # ------------------------------------------------------
    # BUILD STATEMENT WITH RUNNING BALANCE
    # ------------------------------------------------------
    def _get_statement_lines_with_balance(self, account_type, date_from, date_to):
        """Returns full list of statement rows including running balance."""
        opening_balance = self._get_opening_balance(account_type, date_from)

        # Query lines inside date range
        domain = [
            # ("partner_id", "=", partner.id),
            ("account_id.account_type", "=", account_type),
            ('move_id.move_type', 'in', ['out_invoice', 'out_refund']),
            ("parent_state", "=", "posted"),
        ]
        if date_from:
            domain.append(("date", ">=", date_from))
        if date_to:
            domain.append(("date", "<=", date_to))

        aml = self.env["account.move.line"].search(domain, order="date asc, id asc")

        running_balance = opening_balance
        results = []

        # ------------------------------------------------------
        # OPENING BALANCE ROW (fake date ensures top position)
        # ------------------------------------------------------
        if date_from:
            fake_date = fields.Date.to_date(date_from) - timedelta(days=1)
        else:
            fake_date = None

        # results.append({
        #     "date": fake_date,
        #     "move": "Opening Balance",
        #     "reference": "",
        #     "due_date": None,
        #     "debit": opening_balance if opening_balance > 0 else 0.0,
        #     "credit": -opening_balance if opening_balance < 0 else 0.0,
        #     "balance": opening_balance,
        #     "document_type": "",
        #     "invoice_serie": "",
        #     "invoice_number": "",
        #     "partner_document_type": "",
        #     "partner_document_number": "",
        #     "partner_name": "",
        #     "amount_base": 0.00,
        #     "amount_exportation": 0.00,
        #     "amount_igv": 0.00,
        #     "amount_exonerated": 0.00,
        #     "amount_unaffected": 0.00,
        #     "amount_isc": 0.00,
        #     "amount_icbper": 0.00,
        #     "amount_others": 0.00,
        #     "amount_total": 0.00,
        #     "currency_rate": 0.00,
        #     "currency_name": "",
        #     "reversed_type": "",
        #     "reversed_date": None,
        #     "reversed_serie": "",
        #     "reversed_number": "",
        #     "account_base": "",
        #     "account_icbper": "",
        #     "account_others": "",
        #     "account_total": "",
        #     "igv_percent": 0.00,
        #     "glosa": ""
        # })

        # ------------------------------------------------------
        # NORMAL TRANSACTION LINES
        # ------------------------------------------------------
        for line in aml:
            debit = line.debit or 0.0
            credit = line.credit or 0.0
            running_balance += (debit - credit)

            move = line.move_id

            # -----------------------------------------
            # Reference logic (FINAL & SIMPLE)
            # -----------------------------------------
            if move.move_type == "out_invoice":
                # Customer invoice ONLY
                reference = move.payment_reference or ""
            else:
                # Customer payment, vendor bill, vendor payment, everything else
                reference = move.ref or ""
            
            # tax data
            mnt_tax = self._get_amount_tax(move)
            # reversal data
            (
                reversed_type,
                reversed_serie,
                reversed_number,
                reversed_date,
            ) = self._get_reversed_entry(move)

            results.append({
                "date": line.date,
                "move": move.name,
                "reference": reference,
                "due_date": line.date_maturity,
                "debit": debit,
                "credit": credit,
                "balance": running_balance,
                "document_type": move.l10n_latam_document_type_id and move.l10n_latam_document_type_id.code or "",
                "invoice_serie": self._get_einvoice_number(move)[0] or "",
                "invoice_number": self._get_einvoice_number(move)[1] or "",
                "partner_document_type": self._get_partner_document_type(move) or "",
                "partner_document_number": self._get_partner_document_number(move) or "",
                "partner_name": self._get_partner_name(move) or "",
                # Report Line data
                "amount_base": self._get_amount_base(move),
                "amount_exportation": self._get_amount_tax_base(move, '9995'),
                "amount_igv": mnt_tax["amount_igv"],
                "amount_exonerated": self._get_amount_tax_base(move, '9997'),
                "amount_unaffected": self._get_amount_tax_base(move, '9998'),
                "amount_isc": 0.00,
                "amount_icbper": mnt_tax["amount_icbper"],
                "amount_others": 0.00,
                "amount_total": self._get_amount_total_signed(move),
                "currency_rate": self._get_currency_rate(move),
                "currency_name": move.currency_id.name or "",
                # Reversal data
                "reversed_type": reversed_type,
                "reversed_date": reversed_date,
                "reversed_serie": reversed_serie,
                "reversed_number": reversed_number,
                # others
                "usd_equivalent": line.amount_currency * move._get_sign() if line.currency_id.name == 'USD' else 0.00,
                "pay_condition": 'CRE' if line.date_maturity > line.date else 'CON',
                "account_base": self._get_account_base(move),
                "account_icbper": mnt_tax["account_icbper"],
                "account_others": "",
                "account_total": line.account_id.code,
                "igv_percent": self._get_igv_percent(move),
                # "glosa": dict(move._fields['l10n_pe_edi_odoofact_operation_type'].selection).get(move.l10n_pe_edi_odoofact_operation_type) or ""
                "glosa": move.with_context(lang=self.env.user.lang)._fields['l10n_pe_edi_odoofact_operation_type'].convert_to_export(move.l10n_pe_edi_odoofact_operation_type, move) or ""
            })

        return results

    
    # get serie and numero
    def _get_einvoice_number(self, move):
        serie = number = ""
        if move.move_type in ["out_invoice", "out_refund", "out_receipt"] and move.name:
            inv_number = move.name.split("-")
            if len(inv_number) == 2:
                serie = inv_number[0]
                number = inv_number[1]
        elif move.move_type in ["in_invoice", "in_refund", "in_receipt"] and move.ref:
            inv_number = move.ref.split("-")
            if len(inv_number) == 2:
                serie = inv_number[0]
                number = inv_number[1]
        return serie, number

    def _get_partner_document_type(self, move):
        partner_document_type = False
        if move.state != "cancel":
            partner_document_type = (
                move.partner_id.commercial_partner_id.l10n_latam_identification_type_id
                and move.partner_id.commercial_partner_id.l10n_latam_identification_type_id.l10n_pe_vat_code
                or ""
            )
        return partner_document_type

    def _get_partner_document_number(self, move):
        partner_document_number = False
        if move.state != "cancel":
            partner_document_number = (
                move.partner_id.commercial_partner_id.vat
                and move.partner_id.commercial_partner_id.vat
                or ""
            )
        return partner_document_number

    def _get_partner_name(self, move):
        partner_name = (
            move.partner_id.commercial_partner_id.name
            or move.partner_id.commercial_partner_id.name
        )
        if move.state == "cancel" and move.move_type in [
            "out_invoice",
            "out_refund",
            "out_receipt",
        ]:
            partner_name = False
        return partner_name

    def _get_amount_base(self, move):
        """Get the Amount Affected by IGV"""
        sign = move._get_sign()
        total_untaxed = 0.00
        # Affected by IGV
        for line in move.line_ids:
            if any(tax.l10n_pe_edi_tax_code in ["1000"] for tax in line.tax_ids):
                # Untaxed amount.
                total_untaxed += line.balance
        if move.state == "cancel" and move.move_type in [
            "out_invoice",
            "out_refund",
            "out_receipt",
        ]:
            total_untaxed = 0.00
        return abs(total_untaxed) * sign
    
    def _get_amount_tax_base(self, move, tax_code=False):
        """Get the Amount Tax by Group: IGV, ISC, EXO, INA, ICBPER and OTROS"""
        if not tax_code:
            return 0.0
        sign = move._get_sign()
        amount = sum(
            [
                x.debit - x.credit
                for x in move.line_ids
                if any(tax.l10n_pe_edi_tax_code in [tax_code] for tax in x.tax_ids)
            ]
        )
        if move.state == "cancel" and move.move_type in [
                "out_invoice",
                "out_refund",
                "out_receipt",
            ]:
            amount = 0.0
        return abs(amount) * sign

    def _get_amount_tax(self, move):
        """Get the Amount Tax by Group: IGV, ISC, EXO, INA, ICBPER and OTROS"""
        sign = move._get_sign()
        amount_free = 0.0
        amount_exonerated = 0.0
        amount_unaffected = 0.0
        amount_igv = 0.0
        amount_isc = 0.0
        amount_icbper = 0.0
        account_icbper = ""
        for line in move.line_ids.filtered(lambda x: x.display_type == "product"):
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
        for line in move.line_ids.filtered(lambda x: x.display_type == "tax"):
            if line.tax_group_id.name == "IGV":
                # amount_igv += line.amount_currency
                amount_igv += line.credit - line.debit
            if line.tax_group_id.name == "ISC":
                amount_isc += line.credit - line.debit
            if line.tax_group_id.name == "ICBPER":
                amount_icbper += line.credit - line.debit
                account_icbper = line.account_id.code
        if move.state == "cancel" and move.move_type in [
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
            "account_icbper": account_icbper,
        }
        return values

    def _get_amount_total_signed(self, move):
        """Get the Amount Total"""
        sign = move._get_sign()
        amount_total_signed = move.amount_total_signed
        if move.state == "cancel" and move.move_type in [
            "out_invoice",
            "out_refund",
            "out_receipt",
        ]:
            amount_total_signed = 0.00
        return abs(amount_total_signed) * sign

    def _get_currency_rate(self, move):
        move.ensure_one()
        currency_rate = 1
        origin_document = move.debit_origin_id or move.reversed_entry_id
        if move.invoice_currency_rate != 0.0 and not origin_document:
            currency_rate = 1 / move.invoice_currency_rate
        if origin_document:
            currency_rate = origin_document.invoice_currency_rate != 0.0 and 1 / origin_document.invoice_currency_rate or 1.0
        return currency_rate

    def _get_reversed_entry(self, move):
        reversal_type = move.l10n_pe_edi_origin_move_type == "1" and "01" or "03"
        reversal_serie = move.l10n_pe_edi_origin_move_serie or ""
        reversal_number = move.l10n_pe_edi_origin_move_number or ""
        reversal_date = move.l10n_pe_edi_origin_move_date or None
        return reversal_type, reversal_serie, reversal_number, reversal_date

    def _get_account_base(self, move):
        """Get the Account Affected by IGV"""
        account_base = ""
        # Affected by IGV
        for line in move.line_ids:
            if any(tax.l10n_pe_edi_tax_code in ["1000"] for tax in line.tax_ids):
                account_base = line.account_id.code
                break
        return account_base

    def _get_igv_percent(self, move):
        """Get the Percentage of IGV"""
        amount_percent = 0.0
        # Affected by IGV
        for line in move.line_ids:
            for tax in line.tax_ids:
                if tax.l10n_pe_edi_tax_code in ["1000"]:
                    amount_percent = tax.amount
                    break
        return amount_percent


    # ------------------------------------------------------
    # TOTALS (we don't use them in UI, but kept for compatibility)
    # ------------------------------------------------------
    def _compute_totals(self, lines):
        return {"total_due": 0.0, "total_overdue": 0.0}
