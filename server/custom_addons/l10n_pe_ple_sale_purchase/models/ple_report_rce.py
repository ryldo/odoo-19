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


class PleReportRce(models.Model):
    _name = "l10n_pe.ple.report.rce"
    _inherit = "l10n_pe.ple.report.purchase"
    _description = "SIRE Report rce"

    file_ids = fields.One2many(
        "ple.report.file.rce", "report_id", string="Report Files", copy=False
    )
    line_ids = fields.One2many(
        "l10n_pe.ple.report.line.rce",
        "report_id",
        string="Report lines",
        copy=True,
        readonly=True,
        # states={"draft": [("readonly", False)], "in_progress": [("readonly", False)]},
    )
    opportunity_eeff_code = fields.Selection(
        selection_add=[
            ("01", "01- RCE Cuando acepta la propuesta"),
            ("02", "02- RCE Cuando reemplaza la propuesta"),
            ("03", "03- RCE Cuando realiza ajustes posteriores"),
            ("09", "04- Reporte de Ajustes Posteriores de Periodos Anteriores al Nuevo Sistema de Registros - Formato Genera"),
        ],
        ondelete={
            "01": "set default",
            "02": "set default",
            "03": "set default",
            "09": "set default",
        },
        string="Code Opportunity EEFF",
        default='02',
        required=False,
        copy=False,
        tracking=True,
    )

    # -------------------------------------------------------------------------
    # BUSINESS METHODS
    # -------------------------------------------------------------------------
    
    def _get_txt_file_name(self, report_id=False, code_id=False):
        '''
        POS.  | NEMOTÉCNICO | DESCRIPCION
        ------ ------------- --------------------------
        01-02 | LE          | Identiﬁcador ﬁjo 'LE'
        03-13 | RRRRRRRRRRR | RUC del deudor tributario
        14-17 | AAAA        | Año, aplica a todos los libros
        18-19 | MM          | Mes, aplica a los libros de periodicidad mensual
        20-21 | DD          | Para el RCE se considera '00'
        22-27 | LLLLLL      | Identiﬁcador del libro
        28-29 | CC          | Código de oportunidad de presentación del RVIE/RCE
        30-30 | O           | Indicador de operaciones
        31-31 | I           | Indicador del contenido del libro o registro
        32-32 | M           | Indicador de la moneda utilizada
        33-33 | G           | Indicador de libro electrónico generado por el MIGE IGV/RCE
        34-34 | N           | Correlativo de los ajustes posteriores
        '''
        if report_id and code_id:
            txt_file_name = "%s%s%s%s%s%s%s%s%s%s%s.txt" % (
                # POS.  | NEMOTÉCNICO | DESCRIPCION
                # ------ ------------- --------------------------
                # 01-02 | LE          | Identiﬁcador ﬁjo 'LE'
                'LE',
                # 03-13 | RRRRRRRRRRR | RUC del deudor tributario
                report_id.company_id.partner_id.vat and report_id.company_id.partner_id.vat.zfill(11) or '00000000000',
                # 14-17 | AAAA        | Año, aplica a todos los libros
                report_id.date_from.strftime("%Y"),
                # 18-19 | MM          | Mes, aplica a los libros de periodicidad mensual
                report_id.date_from.strftime("%m"),
                # 20-21 | DD          | Para el RCE se considera '00'
                '00',
                # 22-27 | LLLLLL      | Identiﬁcador del libro
                code_id.code,
                # 28-29 | CC          | Código de oportunidad de presentación del RVIE/RCE
                report_id.opportunity_eeff_code or "01",
                # 30-30 | O           | Indicador de operaciones
                report_id.operations_indicator,
                # 31-31 | I           | Indicador del contenido del libro o registro
                report_id.content_indicator,
                # 32-32 | M           | Indicador de la moneda utilizada
                report_id.currency_indicator,
                # 33-33 | G           | Indicador de libro electrónico generado por el MIGE IGV/RCE - ( Fijo)
                '2',
                # 34-34 | N           | Correlativo de los ajustes posteriores
                # 'N'
            )
        else:
            txt_file_name = "TXT File"
        return txt_file_name

    def _get_data_lines_84(self, line_ids):
        """Get data for the Report with code 8.4"""
        data = []
        for line in line_ids:
            data.append(
                {
                    "column_1": line.company_id.vat or '00000000000',
                    "column_2": line.company_id.name,
                    "column_3": line.invoice_date and line.invoice_date.strftime("%Y%m") or "",
                    "column_4": "",
                    "column_5": line.invoice_date and line.invoice_date.strftime("%d/%m/%Y") or "",
                    "column_6": line.invoice_date_due and line.invoice_date_due.strftime("%d/%m/%Y") or "",
                    "column_7": line.document_type,
                    "column_8": line.invoice_serie,
                    "column_9": line.date and line.date.strftime("%Y") or "",
                    "column_10": line.invoice_number,
                    "column_11": "",
                    "column_12": line.partner_document_type,
                    "column_13": line.partner_document_number,
                    "column_14": line.partner_name,
                    "column_15": "{:.2f}".format(line.amount_base),
                    "column_16": "{:.2f}".format(line.amount_igv),
                    "column_17": "{:.2f}".format(0.0),
                    "column_18": "{:.2f}".format(0.0),
                    "column_19": "{:.2f}".format(0.0),
                    "column_20": "{:.2f}".format(0.0),
                    "column_21": "{:.2f}".format(0.0),
                    "column_22": "{:.2f}".format(line.amount_isc),
                    "column_23": "{:.2f}".format(line.amount_icbper),
                    "column_24": "{:.2f}".format(line.amount_others),
                    "column_25": "{:.2f}".format(line.amount_total),
                    "column_26": line.currency_name,
                    "column_27": "{:.3f}".format(line.currency_rate),
                    "column_28": line.reversed_date and line.reversed_date.strftime("%d/%m/%Y") or "",
                    "column_29": line.reversed_type,
                    "column_30": line.reversed_serie,
                    "column_31": "{:.2f}".format(0.0),
                    "column_32": line.reversed_number,
                    "column_33": "",
                    "column_34": "",
                    "column_35": "",
                    "column_36": "",
                    "column_37": "",
                    "column_38": "",
                    "column_39": "",
                    "column_40": "",
                    "column_41": "",
                }
            )
      
        return data
   
    def button_open_lines(self):
        """Redirect the user to the line(s) of this report.
        :return:    An action on l10n_pe.ple.report.line.rce.
        """
        self.ensure_one()
        action = super(PleReportRce, self).button_open_lines()
        # Adding the res_model
        action.update({"res_model": "l10n_pe.ple.report.line.rce"})
        return action

    def button_open_files(self):
        """Redirect the user to the File(s) of this report.
        :return:    An action on ple.report.file.rce.
        """
        self.ensure_one()
        action = super(PleReportRce, self).button_open_files()
        # Adding the res_model
        action.update({"res_model": "ple.report.file.rce"})
        return action


class PleReportRceLine(models.Model):
    _name = "l10n_pe.ple.report.line.rce"
    _inherit = "l10n_pe.ple.report.line.purchase"
    _description = "SIRE Report RCE lines"

    report_id = fields.Many2one(
        "l10n_pe.ple.report.rce",
        string="SIRE report",
        index=True,
        readonly=True,
        auto_join=True,
        ondelete="cascade",
        check_company=True,
    )

    # -------------------------------------------------------------------------
    # ONCHANGE METHODS
    # -------------------------------------------------------------------------

    @api.onchange("move_id")
    def _onchange_move_id(self):
        super(PleReportRceLine, self)._onchange_move_id()

    # -------------------------------------------------------------------------
    # BUSINESS METHODS
    # -------------------------------------------------------------------------
    
    #TODO

class PleReportFileRce(models.Model):
    _name = "ple.report.file.rce"
    _inherit = "ple.report.file.purchase"
    _description = "SIRE report files rce"

    report_id = fields.Many2one(
        "l10n_pe.ple.report.rce",
        string="SIRE report",
        index=True,
        auto_join=True,
        ondelete="cascade",
    )
