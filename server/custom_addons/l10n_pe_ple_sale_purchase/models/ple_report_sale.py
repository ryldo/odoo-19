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
from odoo.tools import _


class PleReportSale(models.Model):
    _name = "l10n_pe.ple.report.sale"
    _inherit = "l10n_pe.ple.report"
    _description = "PLE Report Sale"

    file_ids = fields.One2many(
        "ple.report.file.sale", "report_id", string="Report Files", copy=False
    )
    line_ids = fields.One2many(
        "l10n_pe.ple.report.line.sale",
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
        domain = super(PleReportSale, self)._get_move_domain()
        return domain + [
            ("state", "in", ["posted", "cancel"]),
            ("move_type", "in", ["out_invoice", "out_refund", "out_receipt"]),
            ("name", "!=", "/"),
        ]

    def _get_data_lines_141(self, line_ids):
        """Get data for the Report with code 14.1"""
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
                    "column_13": "{:.2f}".format(line.amount_exportation),
                    "column_14": "{:.2f}".format(line.amount_base),
                    "column_15": "{:.2f}".format(line.amount_discount_base),
                    "column_16": "{:.2f}".format(line.amount_igv),
                    "column_17": "{:.2f}".format(line.amount_discount_igv),
                    "column_18": "{:.2f}".format(line.amount_exonerated),
                    "column_19": "{:.2f}".format(line.amount_unaffected),
                    "column_20": "{:.2f}".format(line.amount_isc),
                    "column_21": "{:.2f}".format(0.0),
                    "column_22": "{:.2f}".format(0.0),
                    "column_23": "{:.2f}".format(line.amount_icbper),
                    "column_24": "{:.2f}".format(line.amount_others),
                    "column_25": "{:.2f}".format(line.amount_total),
                    "column_26": line.currency_name,
                    "column_27": "{:.3f}".format(line.currency_rate),
                    "column_28": line.reversed_date
                    and line.reversed_date.strftime("%d/%m/%Y") 
                    or "",
                    "column_29": line.reversed_type,
                    "column_30": line.reversed_serie,
                    "column_31": line.reversed_number,
                    "column_32": "",
                    "column_33": "",
                    "column_34": "",
                    "column_35": line.state_line,
                    "column_36": "",
                }
            )
      
        return data

    def _get_data_lines_142(self, line_ids):
        """Get data for the Report with code 14.2"""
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
                    "column_24": "",
                    "column_25": "",
                    "column_26": line.state_line,
                    "column_27": "",
                }
            )
        
        return data

    def button_open_lines(self):
        """Redirect the user to the line(s) of this report.
        :return:    An action on l10n_pe.ple.report.line.sale.
        """
        self.ensure_one()
        action = super(PleReportSale, self).button_open_lines()
        # Adding the res_model
        action.update({"res_model": "l10n_pe.ple.report.line.sale"})
        return action

    def button_open_files(self):
        """Redirect the user to the File(s) of this report.
        :return:    An action on ple.report.file.sale.
        """
        self.ensure_one()
        action = super(PleReportSale, self).button_open_files()
        # Adding the res_model
        action.update({"res_model": "ple.report.file.sale"})
        return action


class PleReportSaleLine(models.Model):
    _name = "l10n_pe.ple.report.line.sale"
    _inherit = "l10n_pe.ple.report.line"
    _description = "PLE Report Sale lines"
    _order = "invoice_serie, invoice_number, date"

    amount_base = fields.Float("Base Amount", digits=(16, 2),
                            #    states={"posted": [("readonly", True)]}
                               )
    amount_exportation = fields.Float("Exportation Amount", digits=(16, 2),
                                    #   states={"posted": [("readonly", True)]}
                                      )
    amount_discount_base = fields.Float(
        "Discount Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_discount_igv = fields.Float(
        "Discount IGV Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_igv = fields.Float(
        "IGV Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_exonerated = fields.Float(
        "Exonerated Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_unaffected = fields.Float(
        "Unaffected Amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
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
        "l10n_pe.ple.report.sale",
        string="PLE report",
        index=True,
        readonly=True,
        auto_join=True,
        ondelete="cascade",
        check_company=True,
    )
    # Estado que identifica la oportunidad de la anotación o indicación si ésta corresponde a alguna de las situaciones previstas en el inciso e) del artículo 8° de la Resolución de Superintendencia N.° 286-2009/SUNAT.
    state_line = fields.Selection(
        string="State",
        selection=[("0", "0"), ("1", "1"), ("2", "2"), ("8", "8"), ("9", "9")],
        help="Registrar '0' cuando la operación (anotación optativa sin efecto en el IGV) corresponde al periodo."
        "Registrar '1' cuando la operación (ventas gravadas, exoneradas, inafectas y/o exportaciones) corresponde al periodo, así como a las Notas de Crédito y Débito emitidas en el periodo."
        "Registrar '2' cuando el documento ha sido inutilizado durante el periodo previamente a ser entregado, emitido o durante su emisión."
        "Registrar '8' cuando la operación (ventas gravadas, exoneradas, inafectas y/o exportaciones) corresponde a un periodo anterior y NO ha sido anotada en dicho periodo."
        "Registrar '9' cuando la operación (ventas gravadas, exoneradas, inafectas y/o exportaciones) corresponde a un periodo anterior y SI ha sido anotada en dicho periodo.",
        # states={"posted": [("readonly", True)]},
    )

    # -------------------------------------------------------------------------
    # ONCHANGE METHODS
    # -------------------------------------------------------------------------

    @api.onchange("move_id")
    def _onchange_move_id(self):
        super(PleReportSaleLine, self)._onchange_move_id()
        if self.move_id:
            self.move_line_id = (
                self.move_id.line_ids and self.move_id.line_ids[0] or False
            )
            # Report Line data
            self.amount_base = self.move_id._get_amount_base()
            self.amount_exportation = self.move_id._get_amount_tax_base('9995')
            mnt_tax = self.move_id._get_amount_tax()
            self.amount_igv = mnt_tax["amount_igv"]
            self.amount_exonerated = self.move_id._get_amount_tax_base('9997')
            self.amount_unaffected = self.move_id._get_amount_tax_base('9998')
            self.amount_isc = 0.00
            self.amount_icbper = mnt_tax["amount_icbper"]
            self.amount_others = 0.00

            # self.amount_base = self.move_id._get_amount_base()
            # self.amount_exportation = self.move_id._get_amount_tax('9995')
            # # mnt_tax = self.move_id._get_amount_tax()
            # self.amount_igv = self.move_id._get_amount_tax('1000')
            # self.amount_exonerated = self.move_id._get_amount_tax('9997')
            # self.amount_unaffected = self.move_id._get_amount_tax('9998')
            # self.amount_isc = self.move_id._get_amount_tax('2000')
            # self.amount_icbper = self.move_id._get_amount_tax('7152')
            # self.amount_others = self.move_id._get_amount_tax('9999')
            self.amount_total = self.move_id._get_amount_total_signed()
            self.currency_rate = self.move_id._get_currency_rate()
            self.currency_name = self.move_id.currency_id.name or ""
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
            self.partner_document_type = self.move_id._get_partner_document_type() or ""
            self.partner_document_number = (
                self.move_id._get_partner_document_number() or ""
            )
            self.partner_name = self.move_id._get_partner_name() or _("Nulled")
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
            self.invoice_serie = self._get_einvoice_number(self.move_id)[0] or ""
            self.invoice_number = self._get_einvoice_number(self.move_id)[1] or ""

    # -------------------------------------------------------------------------
    # BUSINESS METHODS
    # -------------------------------------------------------------------------

    def get_state_line(self, move_id=False, report_id=False):
        """Registrar '0' cuando la operación (anotación optativa sin efecto en el IGV) corresponde al periodo.
        Registrar '1' cuando la operación (ventas gravadas, exoneradas, inafectas y/o exportaciones) corresponde al periodo, así como a las Notas de Crédito y Débito emitidas en el periodo.
        Registrar '2' cuando el documento ha sido inutilizado durante el periodo previamente a ser entregado, emitido o durante su emisión.
        Registrar '8' cuando la operación (ventas gravadas, exoneradas, inafectas y/o exportaciones) corresponde a un periodo anterior y NO ha sido anotada en dicho periodo.
        Registrar '9' cuando la operación (ventas gravadas, exoneradas, inafectas y/o exportaciones) corresponde a un periodo anterior y SI ha sido anotada en dicho periodo.
        """
        state = super(PleReportSaleLine, self).get_state_line(move_id, report_id)
        if move_id and report_id:
            if move_id.state == "cancel":
                state = "2"
            elif (
                move_id.date >= report_id.date_from
                and move_id.date <= report_id.date_to
            ):
                state = "1"
        return state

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
    
    def verify_line(self):
        warning_message = ""
        if self.invoice_date and self.invoice_date > self.report_id.date_to:
            warning_message += _("CUO Number: %s - %s, ERROR: %s \n") % (
                self.cuo_number,
                self.cuo_sequence,
                _("The Invoice date is not in the period"),
            )
        return warning_message


class PleReportFileSale(models.Model):
    _name = "ple.report.file.sale"
    _inherit = "ple.report.file"
    _description = "PLE report files Sale"

    report_id = fields.Many2one(
        "l10n_pe.ple.report.sale",
        string="PLE report",
        index=True,
        auto_join=True,
        ondelete="cascade",
    )
