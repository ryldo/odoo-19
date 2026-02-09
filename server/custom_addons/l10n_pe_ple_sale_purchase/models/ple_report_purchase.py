###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################


from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.tools import _


# Purchase Report 8.1 and 8.3
class PleReportPurchase(models.Model):
    _name = "l10n_pe.ple.report.purchase"
    _inherit = "l10n_pe.ple.report"
    _description = "PLE Report Purchase"

    file_ids = fields.One2many(
        "ple.report.file.purchase", "report_id", string="Report Files", copy=False
    )
    line_ids = fields.One2many(
        "l10n_pe.ple.report.line.purchase",
        "report_id",
        string="Report lines",
        copy=True,
        readonly=True,
        # states={"draft": [("readonly", False)], "in_progress": [("readonly", False)]},
    )
    opportunity_eeff_code = fields.Selection(
        selection_add=[
            ("00", "00- Mensual"),
            ("01", "01- Al 31 de diciembre"),
            ("02", "02- Al 31 de enero, por modificacion del porcentaje"),
            ("03", "03- Al 30 de junio, por modificacion del coeficiente o porcentaje"),
            ("04", "04- Al ultimo dia del mes que sustentara la suspension o modificacion del coeficiente (distinto al 31 de enero o 30 de junio)"),
            ("05", "05- Al día anterior a la entrada en vigencia de la fusión, escisión y demás formas de reorganización de sociedades o empresas o extinción de la persona jurídica"),
            ("06", "06- A la fecha del balance de liquidación, cierre o cese definitivo del deudor tributario"),
            ("07", "07- A la fecha de presentación para libre propósito")],
        ondelete={
            "00": "set default",
            "01": "set default",
            "02": "set default",
            "03": "set default",
            "04": "set default",
            "05": "set default",
            "06": "set default",
            "07": "set default",
        },
        string="Code Opportunity EEFF",
        required=True,
        copy=False,
        default="00",
        tracking=True,
    )

    # -------------------------------------------------------------------------
    # BUSINESS METHODS
    # -------------------------------------------------------------------------

    def _get_move_domain(self):
        domain = super(PleReportPurchase, self)._get_move_domain()
        # Getting valid invoices according the document type: all - 91,97,98
        type_ids = self.env["l10n_latam.document.type"].search(
            [("code", "not in", ["91", "97", "98"])]
        )
        return domain + [
            ("state", "in", ["posted"]),
            ("move_type", "in", ["in_invoice", "in_refund", "in_receipt"]),
            ("l10n_latam_document_type_id", "in", type_ids.ids),
        ]

    def _get_data_lines_81(self, line_ids):
        """Get data for the Report with code 8.1"""
        data = []
        for line in line_ids:
            data.append(
                {
                    "column_1": line.period,
                    "column_2": line.cuo_number,
                    "column_3": line.cuo_sequence,
                    "column_4": line.invoice_date
                    and line.invoice_date.strftime("%d/%m/%Y")
                    or "",
                    "column_5": line.invoice_date_due
                    and line.invoice_date_due.strftime("%d/%m/%Y")
                    or "",
                    "column_6": line.document_type,
                    "column_7": line.invoice_serie,
                    "column_8": line.dua_year or "",
                    "column_9": line.invoice_number,
                    "column_10": "",
                    "column_11": line.partner_document_type,
                    "column_12": line.partner_document_number,
                    "column_13": line.partner_name,
                    "column_14": "{:.2f}".format(line.amount_base),
                    "column_15": "{:.2f}".format(line.amount_igv),
                    "column_16": "{:.2f}".format(0.0),
                    "column_17": "{:.2f}".format(0.0),
                    "column_18": "{:.2f}".format(0.0),
                    "column_19": "{:.2f}".format(0.0),
                    "column_20": "{:.2f}".format(line.amount_unaffected),
                    "column_21": "{:.2f}".format(line.amount_isc),
                    "column_22": "{:.2f}".format(line.amount_icbper),
                    "column_23": "{:.2f}".format(line.amount_others),
                    "column_24": "{:.2f}".format(line.amount_total),
                    "column_25": line.currency_name,
                    "column_26": "{:.3f}".format(line.currency_rate),
                    "column_27": line.reversed_date
                    and line.reversed_date.strftime("%d/%m/%Y")
                    or "",
                    "column_28": line.reversed_type,
                    "column_29": line.reversed_serie,
                    "column_30": line.dua_dependency or "",
                    "column_31": line.reversed_number,
                    "column_32": line.detraction_payment_date
                    and line.detraction_payment_date.strftime("%d/%m/%Y")
                    or "",
                    "column_33": line.detraction_payment_number,
                    "column_34": line.retention and "1" or "",
                    "column_35": line.purchase_invoice_clasification,
                    "column_36": line.contract_number or "",
                    "column_37": line.error_1 and "1" or "",
                    "column_38": line.error_2 and "1" or "",
                    "column_39": line.error_3 and "1" or "",
                    "column_40": line.error_4 and "1" or "",
                    "column_41": line.paid_indicator and "1" or "",
                    "column_42": line.state_line,
                    "column_43": "",
                }
            )
        return data

    def _get_data_lines_83(self, line_ids):
        """Get data for the Report with code 8.3"""
        data = []
        for line in line_ids:
            data.append(
                {
                    "column_1": line.period,
                    "column_2": line.cuo_number,
                    "column_3": line.cuo_sequence,
                    "column_4": line.invoice_date
                    and line.invoice_date.strftime("%d/%m/%Y")
                    or "",
                    "column_5": line.invoice_date_due
                    and line.invoice_date_due.strftime("%d/%m/%Y")
                    or "",
                    "column_6": line.document_type,
                    "column_7": line.invoice_serie,
                    "column_8": line.invoice_number,
                    "column_9": "",
                    "column_10": line.partner_document_type,
                    "column_11": line.partner_document_number,
                    "column_12": line.partner_name,
                    "column_13": "{:.2f}".format(line.amount_base),
                    "column_14": "{:.2f}".format(line.amount_igv),
                    "column_15": "{:.2f}".format(line.amount_icbper),
                    "column_16": "{:.2f}".format(line.amount_others),
                    "column_17": "{:.2f}".format(line.amount_total),
                    "column_18": line.currency_name,
                    "column_19": "{:.3f}".format(line.currency_rate),
                    "column_20": line.reversed_date
                    and line.reversed_date.strftime("%d/%m/%Y")
                    or "",
                    "column_21": line.reversed_type,
                    "column_22": line.reversed_serie,
                    "column_23": line.reversed_number,
                    "column_24": line.detraction_payment_date
                    and line.detraction_payment_date.strftime("%d/%m/%Y")
                    or "",
                    "column_25": line.detraction_payment_number,
                    "column_26": line.retention and "1" or "",
                    "column_27": line.purchase_invoice_clasification,
                    "column_28": line.error_1 and "1" or "",
                    "column_29": line.error_2 and "1" or "",
                    "column_30": line.error_3 and "1" or "",
                    "column_31": line.paid_indicator and "1" or "",
                    "column_32": line.state_line,
                    "column_33": "",
                }
            )
        return data

    def button_open_lines(self):
        """Redirect the user to the line(s) of this report.
        :return:    An action on l10n_pe.ple.report.line.purchase.
        """
        self.ensure_one()
        action = super(PleReportPurchase, self).button_open_lines()
        # Adding the res_model
        action.update({"res_model": "l10n_pe.ple.report.line.purchase"})
        return action

    def button_open_files(self):
        """Redirect the user to the File(s) of this report.
        :return:    An action on ple.report.file.purchase.
        """
        self.ensure_one()
        action = super(PleReportPurchase, self).button_open_files()
        # Adding the res_model
        action.update({"res_model": "ple.report.file.purchase"})
        return action


class PleReportLinePurchase(models.Model):
    _name = "l10n_pe.ple.report.line.purchase"
    _inherit = "l10n_pe.ple.report.line"
    _description = "PLE Report Purchase lines"
    _order = "document_type, invoice_date, date"

    amount_base = fields.Float(
        "Base Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_igv = fields.Float(
        "IGV Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_isc = fields.Float(
        "ISC Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_icbper = fields.Float(
        "ICBPER Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_others = fields.Float(
        "Others", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_total = fields.Float(
        "Total amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_unaffected = fields.Float(
        "Unaffected Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    contract_number = fields.Char(
        string="Contract or Project number", # states={"posted": [("readonly", True)]}
    )
    detraction_payment_date = fields.Date(
        string="Detraction payment Date", # states={"posted": [("readonly", True)]}
    )
    detraction_payment_number = fields.Char(
        string="Detraction payment Number", # states={"posted": [("readonly", True)]}
    )
    dua_dependency = fields.Char(
        string="DUA Dependency Number",
        size=3,
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    dua_year = fields.Char(
        string="DUA Year", copy=False, # states={"posted": [("readonly", True)]}
    )
    error_1 = fields.Boolean(
        string="Error 1", help="Inconsistencia en el tipo de cambio"
    )
    error_2 = fields.Boolean(
        string="Error 2", help="Inconsistencia por proveedores no habidos"
    )
    error_3 = fields.Boolean(
        string="Error 3",
        help="Inconsistencia por proveedores que renunciaron a la exoneracion del Apendice I del IGV",
    )
    error_4 = fields.Boolean(
        string="Error 4",
        help="Inconsistencia por DNIs que fueron utilizados en las Liquidaciones de Compra y que ya cuentan con RUC",
    )
    invoice_date = fields.Date(
        string="Invoice/Bill Date",
        index=True,
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    invoice_date_due = fields.Date(
        string="Due Date",
        index=True,
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    invoice_serie = fields.Char(
        string="Invoice Serie", copy=False, # states={"posted": [("readonly", True)]}
    )
    invoice_number = fields.Char(
        string="Invoice Number", copy=False, # states={"posted": [("readonly", True)]}
    )
    paid_indicator = fields.Boolean(
        string="Paid Indicator",
        help="Indicador de Comprobantes de pago cancelados con medios de pago",
    )
    purchase_invoice_clasification = fields.Char(
        string="Purchase Clasification",
        size=1,
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    retention = fields.Boolean(string="Retention")
    reversed_type = fields.Char(
        string="Origin Document Type",
        size=2,
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    reversed_date = fields.Date(
        string="Origin Document Date",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    reversed_serie = fields.Char(
        string="Origin Document Serie",
        size=4,
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    reversed_number = fields.Char(
        string="Origin Document Number",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    report_id = fields.Many2one(
        "l10n_pe.ple.report.purchase",
        string="PLE report",
        index=True,
        readonly=True,
        auto_join=True,
        ondelete="cascade",
        check_company=True,
    )

    # Estado que identifica la oportunidad de la anotación o indicación si ésta corresponde a un ajuste.
    state_line = fields.Selection(
        string="State",
        selection=[("0", "0"), ("1", "1"), ("6", "6"), ("7", "7"), ("9", "9")],
        help="Registrar '0' cuando el Comprobante de Pago o documento no da derecho al crédito fiscal."
        "Registrar '1' cuando se anota el Comprobante de Pago o documento en el periodo que se emitió o que se pagó el impuesto, según corresponda, y da derecho al crédito fiscal."
        "Registrar '6' cuando la fecha de emisión del Comprobante de Pago o de pago del impuesto, por operaciones que dan derecho a crédito fiscal, es anterior al periodo de anotación y esta se produce dentro de los doce meses siguientes a la emisión o pago del impuesto, según corresponda."
        "Registrar '7' cuando la fecha de emisión del Comprobante de Pago o pago del impuesto, por operaciones que no dan derecho a crédito fiscal, es anterior al periodo de anotación y esta se produce luego de los doce meses siguientes a la emisión o pago del impuesto, según corresponda."
        "Registrar '9' cuando se realice un ajuste o rectificación en la anotación de la información de una operación registrada en un periodo anterior.",
        # states={"posted": [("readonly", True)]},
    )

    # -------------------------------------------------------------------------
    # ONCHANGE METHODS
    # -------------------------------------------------------------------------

    @api.onchange("move_id")
    def _onchange_move_id(self):
        super(PleReportLinePurchase, self)._onchange_move_id()
        if self.move_id:
            self.move_line_id = (
                self.move_id.line_ids and self.move_id.line_ids[0] or False
            )
            # Report Line data
            self.invoice_date = self.move_id.invoice_date or ""
            self.invoice_date_due = (
                self.move_id.invoice_date_due
                and fields.Date.to_string(self.move_id.invoice_date_due)
                or ""
            )
            self.document_type = (
                self.move_id.l10n_latam_document_type_id
                and self.move_id.l10n_latam_document_type_id.code
                or ""
            )
            self.invoice_serie = self._get_einvoice_number(self.move_id)[0] or ""
            self.invoice_number = self._get_einvoice_number(self.move_id)[1] or ""
            self.partner_document_type = self.move_id._get_partner_document_type() or ""
            self.partner_document_number = (
                self.move_id._get_partner_document_number() or ""
            )
            self.partner_name = self.move_id._get_partner_name() or _("Nulled")
            self.amount_base = self.move_id._get_amount_base()
            mnt_tax = self.move_id._get_amount_tax()
            self.amount_igv = abs(mnt_tax["amount_igv"])
            # self.amount_exonerated = self.move_id._get_amount_tax_base('9997')
            self.amount_unaffected = self.move_id._get_amount_tax_base('9998')
            self.amount_isc = 0.00
            self.amount_icbper = mnt_tax["amount_icbper"]
            self.amount_others = 0.00
            self.amount_total = self.move_id._get_amount_total_signed()
            self.currency_name = self.move_id.currency_id.name or ""
            self.currency_rate = self.move_id._get_currency_rate()
            (
                reversed_type,
                reversed_serie,
                reversed_number,
                reversed_date,
            ) = self.move_id._get_reversed_entry()
            self.reversed_type = reversed_type
            self.reversed_date = reversed_date
            self.reversed_serie = reversed_serie
            self.reversed_number = reversed_number
            self.detraction_payment_date = (
                self.move_id.l10n_pe_edi_detraction_payment_date or ""
            )
            self.detraction_payment_number = (
                self.move_id.l10n_pe_edi_detraction_payment_number or ""
            )
            self.detraction_payment_number = (
                self.move_id.l10n_pe_edi_detraction_payment_number or ""
            )
            self.purchase_invoice_clasification = (
                self.move_id.l10n_pe_edi_purchase_invoice_clasification_id
                and self.move_id.l10n_pe_edi_purchase_invoice_clasification_id.code
                or ""
            )
            self.dua_year = self.move_id.l10n_pe_edi_dua_year or ""
            self.dua_dependency = self.move_id.l10n_pe_edi_dua_dependency or ""

    # -------------------------------------------------------------------------
    # BUSINESS METHODS
    # -------------------------------------------------------------------------

    def get_state_line(self, move_id=False, report_id=False):
        """Registrar '0' cuando el Comprobante de Pago o documento no da derecho al crédito fiscal.
        Registrar '1' cuando se anota el Comprobante de Pago o documento en el periodo que se emitió o que se pagó el impuesto, según corresponda, y da derecho al crédito fiscal.
        Registrar '6' cuando la fecha de emisión del Comprobante de Pago o de pago del impuesto, por operaciones que dan derecho a crédito fiscal, es anterior al periodo de anotación y esta se produce dentro de los doce meses siguientes a la emisión o pago del impuesto, según corresponda.
        Registrar '7' cuando la fecha de emisión del Comprobante de Pago o pago del impuesto, por operaciones que no dan derecho a crédito fiscal, es anterior al periodo de anotación y esta se produce luego de los doce meses siguientes a la emisión o pago del impuesto, según corresponda.
        Registrar '9' cuando se realice un ajuste o rectificación en la anotación de la información de una operación registrada en un periodo anterior.
        """
        state = super(PleReportLinePurchase, self).get_state_line(move_id, report_id)
        if move_id and report_id:
            date_before_year = report_id.date_from + relativedelta(months=-12)
            if move_id.invoice_date < date_before_year:
                state = "7"
            elif move_id.date < report_id.date_from:
                state = "9"
            elif move_id.invoice_date < report_id.date_from:
                state = "6"
            elif (
                move_id.date >= report_id.date_from
                and move_id.date <= report_id.date_to
            ):
                state = "1"
        return state

    def _get_einvoice_number(self, move):
        serie = number = ""
        if move.move_type in ["in_invoice", "in_refund", "in_receipt"] and move.ref:
            inv_number = move.ref.split("-")
            if len(inv_number) == 2:
                serie = inv_number[0]
                number = inv_number[1]
        return serie, number
    
    def verify_line(self):
        warning_message = ""
        if self.invoice_date and self.invoice_date > self.report_id.date_to:
            warning_message += _("CUO Number: %s - %s, ERROR: %s \n") % (
                self.cuo_number,
                self.cuo_sequence,
                _("The Invoice date is not in the period"),
            )
        return warning_message


class PleReportFilePurchase(models.Model):
    _name = "ple.report.file.purchase"
    _inherit = "ple.report.file"
    _description = "PLE report files Purchase"

    report_id = fields.Many2one(
        "l10n_pe.ple.report.purchase",
        string="PLE report",
        index=True,
        auto_join=True,
        ondelete="cascade",
    )
