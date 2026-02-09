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


# Purchase Report 8.2
class PleReportPurchase2(models.Model):
    _name = "l10n_pe.ple.report.purchase2"
    _inherit = "l10n_pe.ple.report"
    _description = "PLE Report Purchase"

    file_ids = fields.One2many(
        "ple.report.file.purchase2", "report_id", string="Report Files", copy=False
    )
    line_ids = fields.One2many(
        "l10n_pe.ple.report.line.purchase2",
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
        domain = super(PleReportPurchase2, self)._get_move_domain()
        # Getting valid invoices according the document type: 91,97,98
        type_ids = self.env["l10n_latam.document.type"].search(
            [("code", "in", ["91", "97", "98"])]
        )
        return domain + [
            ("state", "in", ["posted"]),
            ("move_type", "in", ["in_invoice", "in_refund", "in_receipt"]),
            ("l10n_latam_document_type_id", "in", type_ids.ids),
        ]

    def _get_data_lines_82(self, line_ids):
        """Get data for the Report with code 8.2"""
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
                    "column_5": line.document_type,
                    "column_6": line.invoice_serie,
                    "column_7": line.invoice_number,
                    "column_8": "{:.2f}".format(line.amount_unaffected),
                    "column_9": "{:.2f}".format(line.amount_others),
                    "column_10": "{:.2f}".format(line.amount_total),
                    "column_11": line.reversed_type,
                    "column_12": line.reversed_serie,
                    "column_13": line.reversed_date
                    and line.reversed_date.strftime("%d/%m/%Y")
                    or "",
                    "column_14": line.reversed_number,
                    "column_15": "{:.2f}".format(0.0),
                    "column_16": line.currency_name,
                    "column_17": "{:.3f}".format(line.currency_rate),
                    "column_18": line.country_code,  # Tabla 35 partner --
                    "column_19": line.partner_name,
                    "column_20": line.partner_address or "",
                    "column_21": line.partner_document_number or "",
                    "column_22": line.company_doc_number or "",  # company_doc_number
                    "column_23": line.company_name or "",  # company_name
                    "column_24": line.company_country_code,  # Tabla 35 company
                    "column_25": line.resident_relation,  # Tabla 27
                    "column_26": "{:.2f}".format(line.amount_gross_rent),  # Renta Bruta
                    "column_27": "{:.2f}".format(
                        line.amount_deduction_rent
                    ),  # Costo Enajenacion de bienes
                    "column_28": "{:.2f}".format(line.amount_net_rent),  # Renta Neta
                    "column_29": "{:.2f}".format(line.retention_rate),  # Tasa Retencion
                    "column_30": "{:.2f}".format(
                        line.amount_retention
                    ),  # Impuesto retenido
                    "column_31": line.agreement_to_avoid_double_taxation,  # Tabla 25 --
                    "column_32": line.exemption_applied,  # Tabla 33
                    "column_33": line.rent_type,  # Tabla 31 --
                    "column_34": line.modality_service,  # Tabla 32
                    "column_35": line.applies_art_76 == 1 and 1 or "",  # Aplica Art. 76
                    "column_36": line.state_line,
                    "column_37": "",
                }
            )
        return data

    def button_open_lines(self):
        """Redirect the user to the line(s) of this report.
        :return:    An action on l10n_pe.ple.report.line.purchase.
        """
        self.ensure_one()
        action = super(PleReportPurchase2, self).button_open_lines()
        # Adding the res_model
        action.update({"res_model": "l10n_pe.ple.report.line.purchase2"})
        return action

    def button_open_files(self):
        """Redirect the user to the File(s) of this report.
        :return:    An action on ple.report.file.purchase.
        """
        self.ensure_one()
        action = super(PleReportPurchase2, self).button_open_files()
        # Adding the res_model
        action.update({"res_model": "ple.report.file.purchase2"})
        return action


class PleReportLinePurchase2(models.Model):
    _name = "l10n_pe.ple.report.line.purchase2"
    _inherit = "l10n_pe.ple.report.line"
    _description = "PLE Report Purchase lines"
    _order = "document_type, invoice_date, date"

    amount_total = fields.Float(
        "Total amount", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    invoice_date = fields.Date(
        string="Invoice/Bill Date",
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
        "l10n_pe.ple.report.purchase2",
        string="PLE report",
        index=True,
        readonly=True,
        auto_join=True,
        ondelete="cascade",
        check_company=True,
    )
    support_invoice_type = fields.Char(
        string="Suport Invoice Type",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    support_invoice_serie = fields.Char(
        string="Suport Invoice Serie",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    support_invoice_number = fields.Char(
        string="Suport Invoice Number",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    country_code = fields.Char(
        string="Country Code", copy=False, # states={"posted": [("readonly", True)]}
    )
    company_doc_number = fields.Char(
        string="Company Doc Numbe", copy=False, # states={"posted": [("readonly", True)]}
    )
    company_name = fields.Char(
        string="Company Name", copy=False, # states={"posted": [("readonly", True)]}
    )
    company_country_code = fields.Char(
        string="Company Country Code",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    partner_address = fields.Char(
        string="Partner Address", copy=False, # states={"posted": [("readonly", True)]}
    )
    payment_partner_document_number = fields.Char(
        string="Payment Partner Doc. Number",
        size=15,
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    payment_partner_name = fields.Char(
        string="Payment Partner Name",
        size=100,
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    payment_country_code = fields.Char(
        string="Payment Country Code",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    resident_relation = fields.Char(
        string="Relation Between Partner and Resident",
        size=15,
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    amount_gross_rent = fields.Float(
        "Gross Rent", digits=(12, 2), # states={"posted": [("readonly", True)]}
    )
    amount_deduction_rent = fields.Float(
        "Deduction Rent", digits=(16, 2), # states={"posted": [("readonly", True)]}
    )
    amount_net_rent = fields.Float(
        "Net Rent", digits=(12, 2), # states={"posted": [("readonly", True)]}
    )
    retention_rate = fields.Float(
        "Retention Rate", digits=(3, 3), # states={"posted": [("readonly", True)]}
    )
    amount_retention = fields.Float(
        "Retention Amount", digits=(12, 2), # states={"posted": [("readonly", True)]}
    )
    amount_tax_retention = fields.Float(
        "Tax Retention Amount", digits=(12, 2), # states={"posted": [("readonly", True)]}
    )
    agreement_to_avoid_double_taxation = fields.Char(
        string="Agreements to avoid double taxation",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    exemption_applied = fields.Char(
        string="Exemption applied", copy=False, # states={"posted": [("readonly", True)]}
    )
    rent_type = fields.Char(
        string="Rent type", copy=False, # states={"posted": [("readonly", True)]}
    )
    modality_service = fields.Char(
        string="Modality of the service provided by the non-domiciled",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )
    applies_art_76 = fields.Integer(
        string="Applies Art. 76",
        help="Aplicación del penultimo parrafo del Art. 76° de la Ley del Impuesto a la Renta. Consignar 1 si aplica",
        copy=False,
        # states={"posted": [("readonly", True)]},
    )

    # Estado que identifica la oportunidad de la anotación o indicación si ésta corresponde a un ajuste.
    state_line = fields.Selection(
        string="State",
        selection=[("0", "0"), ("9", "9")],
        help="Registrar '0' cuando la operación (anotación optativa sin efecto en el IGV) corresponde al periodo."
        "Registrar '9' cuando se realice un ajuste o rectificación en la anotación de la información de una operación registrada en un periodo anterior.",
        # states={"posted": [("readonly", True)]},
    )

    # -------------------------------------------------------------------------
    # ONCHANGE METHODS
    # -------------------------------------------------------------------------

    @api.onchange("move_id")
    def _onchange_move_id(self):
        super(PleReportLinePurchase2, self)._onchange_move_id()
        if self.move_id:
            self.move_line_id = (
                self.move_id.line_ids and self.move_id.line_ids[0] or False
            )
            # Report Line data
            self.country_code = self.move_id._get_country_code()
            self.company_country_code = self.move_id._get_company_country_code()
            self.invoice_date = self.move_id.invoice_date or ""
            self.agreement_to_avoid_double_taxation = (
                self.move_id._get_agreement_double_tax_code()
            )
            self.rent_type = self.move_id._get_rent_type_code()
            self.resident_relation = self.move_id._get_resident_relation_code()
            self.exemption_applied = self.move_id._get_exemption_applied_code()
            self.modality_service = self.move_id._get_modality_service_code()
            # self.invoice_date_due = self.move_id.invoice_date_due and fields.Date.to_string(self.move_id.invoice_date_due) or ''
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
            self.amount_isc = 0.0
            self.amount_icbper = mnt_tax["amount_icbper"]
            self.amount_others = 0.0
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
            self.partner_address = self.move_id.partner_id.street

    # -------------------------------------------------------------------------
    # BUSINESS METHODS
    # -------------------------------------------------------------------------

    def get_state_line(self, move_id=False, report_id=False):
        """Registrar '0' cuando la operación (anotación optativa sin efecto en el IGV) corresponde al periodo.
        Registrar '9' cuando se realice un ajuste o rectificación en la anotación de la información de una operación registrada en un periodo anterior.
        """
        state = super(PleReportLinePurchase2, self).get_state_line(move_id, report_id)
        if move_id and report_id:
            if move_id.date < report_id.date_from:
                state = "9"
            elif (
                move_id.date >= report_id.date_from
                and move_id.date <= report_id.date_to
            ):
                state = "0"
        return state

    def _get_einvoice_number(self, move):
        serie = number = ""
        if move.move_type in ["in_invoice", "in_refund", "in_receipt"] and move.ref:
            inv_number = move.ref.split("-")
            if len(inv_number) == 2:
                serie = inv_number[0]
                number = inv_number[1]
            if len(inv_number) == 1:
                serie = ""
                number = inv_number[0]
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


class PleReportFilePurchase2(models.Model):
    _name = "ple.report.file.purchase2"
    _inherit = "ple.report.file"
    _description = "PLE report files Purchase2"

    report_id = fields.Many2one(
        "l10n_pe.ple.report.purchase2",
        string="PLE report",
        index=True,
        auto_join=True,
        ondelete="cascade",
    )
