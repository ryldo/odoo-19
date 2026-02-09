from odoo import models, fields
import base64
from io import BytesIO
import xlsxwriter
from datetime import datetime


class CustomerStatement(models.Model):
    _name = "customer.statement"
    _description = "Customer Statement"
    _rec_name = "partner_id"

    partner_id = fields.Many2one("res.partner", required=False, readonly=True)
    date_from = fields.Date(required=True, readonly=True)
    date_to = fields.Date(required=True, readonly=True)

    company_id = fields.Many2one(
        "res.company",
        default=lambda self: self.env.company,
        readonly=True,
    )

    opening_balance = fields.Float(readonly=True)

    line_ids = fields.One2many(
        "customer.statement.line",
        "statement_id",
        readonly=True,
    )

    # Last balance in the list
    final_balance = fields.Float(readonly=True)

    # ------------------------------------------------------------
    # MAIN STATEMENT GENERATION
    # ------------------------------------------------------------
    def action_get_statement(self):
        mixin = self.env["statement.mixin"]

        # Get opening balance
        self.opening_balance = mixin._get_opening_balance(
            # self.partner_id, 
            "asset_receivable", self.date_from
        )

        # Build transaction lines with running balance
        lines = mixin._get_statement_lines_with_balance(
            # self.partner_id, 
            "asset_receivable",
            self.date_from, self.date_to
        )

        # Remove existing
        self.line_ids.unlink()

        # Insert new
        for l in lines:
            self.env["customer.statement.line"].create({
                "statement_id": self.id,
                "date": l["date"],
                "move": l["move"],
                "reference": l["reference"],
                "due_date": l["due_date"],
                "debit": l["debit"],
                "credit": l["credit"],
                "balance": l["balance"],
                "document_type": l["document_type"],
                "invoice_serie": l["invoice_serie"],
                "invoice_number": l["invoice_number"],
                "partner_document_type": l["partner_document_type"],
                "partner_document_number": l["partner_document_number"],
                "partner_name": l["partner_name"],
                # Report Line data
                "amount_base": l["amount_base"],
                "amount_exportation": l["amount_exportation"],
                "amount_igv": l["amount_igv"],
                "amount_exonerated":l["amount_exonerated"],
                "amount_unaffected": l["amount_unaffected"],
                "amount_isc": l["amount_isc"],
                "amount_icbper": l["amount_icbper"],
                "amount_others": l["amount_others"],
                "amount_total": l["amount_total"],
                "currency_rate": l["currency_rate"],
                "currency_name": l["currency_name"],
                # Reversal data
                "reversed_type": l["reversed_type"],
                "reversed_date": l["reversed_date"],
                "reversed_serie": l["reversed_serie"],
                "reversed_number": l["reversed_number"],
                # Other
                "usd_equivalent": l["usd_equivalent"],
                "pay_condition": l["pay_condition"],
                "account_base": l["account_base"],
                "account_icbper": l["account_icbper"],
                "account_others": l["account_others"],
                "account_total": l["account_total"],
                "igv_percent": l["igv_percent"],
                "glosa": l["glosa"]
            })

        # Last balance
        self.final_balance = lines[-1]["balance"] if lines else 0.0

        return True

    # ------------------------------------------------------------
    # PDF EXPORT
    # ------------------------------------------------------------
    def action_print_pdf(self):
        return self.env.ref(
            "account_statement_reports.asr_customer_statement_report"
        ).report_action(self)

    # ------------------------------------------------------------
    # EXCEL EXPORT (same style as vendor)
    # ------------------------------------------------------------
    def action_export_excel(self):
        """Generate XLSX customer statement."""
        output = BytesIO()
        workbook = xlsxwriter.Workbook(output, {"in_memory": True})
        sheet = workbook.add_worksheet("Customer Statement")
        now = datetime.now()
        fecha_hora = now.strftime('%Y%m%d_%H%M%S')
        company_name = self.env.company.name
        company_name = company_name.replace(' ', '_')

        # Ancho de columnas
        sheet.set_column(0, 0, 2.56)
        sheet.set_column(1, 1, 12.89)
        sheet.set_column(2, 2, 15.89)
        sheet.set_column(3, 3, 10.22)
        sheet.set_column(4, 5, 19.89)
        sheet.set_column(6, 6, 11.89)
        sheet.set_column(7, 7, 29.89)
        sheet.set_column(8, 8, 10.89)
        sheet.set_column(9, 9, 12.89)
        sheet.set_column(10, 10, 37.89)
        sheet.set_column(11, 11, 11.56)
        sheet.set_column(12, 12, 11.56)
        sheet.set_column(13, 19, 12.89)
        sheet.set_column(20, 20, 10.89)
        sheet.set_column(21, 21, 9.89)
        sheet.set_column(22, 22, 3.89)
        sheet.set_column(23, 23, 9.89)
        sheet.set_column(24, 24, 12.89)
        sheet.set_column(25, 25, 4.89)
        sheet.set_column(26, 26, 8.56)
        sheet.set_column(27, 28, 10.11)
        sheet.set_column(29, 29, 15.89)
        sheet.set_column(30, 30, 8.78)
        sheet.set_column(31, 37, 12.89)
        sheet.set_column(38, 38, 9.89)
        sheet.set_column(39, 39, 14.89)
        sheet.set_column(40, 40, 9.89)
        sheet.set_column(41, 41, 10.89)
        sheet.set_column(42, 42, 8.56)
        sheet.set_column(43, 43, 59.89)
        sheet.set_column(44, 44, 10.67)
        sheet.set_column(45, 45, 8.89)
        sheet.set_column(46, 48, 15.11)
        # Alto de filas
        sheet.set_row(9, 32)

        base = workbook.add_format({'font_name': 'Calibri', 'font_size': 8})
        bold = workbook.add_format({'font_name': 'Calibri', 'font_size': 8, "bold": True})
        money = workbook.add_format({'font_name': 'Calibri', 'font_size': 8, "num_format": "#,##0.00"})
        # formats
        header_format = workbook.add_format({
            'font_name': 'Calibri',
            'font_size': 8,
            'align': 'center',
            'valign': 'vcenter',
            'text_wrap': True,
            'border': 1,
        })

        # Title
        sheet.merge_range('B6:AV6', 'REGISTRO DE VENTAS - Contable Financiero SQL - Contasiscorp. 2022',  bold)
        # Header
        sheet.merge_range('B8:B10', 'FECHA DE EMISIÓN DEL COMPROBANTE DE PAGO O DOCUMENTO',  header_format)
        sheet.merge_range('C8:C10', 'FECHA DE VENCIMIENTO O FECHA DE PAGO',  header_format)
        sheet.merge_range('D8:F9', 'COMPROBANTE DE PAGO O DOCUMENTO',  header_format)
        sheet.write(9, 3, "TIPO", header_format)
        sheet.write(9, 4, "N° SERIE/N° SERIE MAQ REGIS", header_format)
        sheet.write(9, 5, "NÚMERO", header_format)
        sheet.merge_range('G8:H8', 'ENTIDAD',  header_format)
        sheet.merge_range('G9:G10', 'CÓDIGO',  header_format)
        sheet.merge_range('H9:H10', 'DESCRIPCIÓN',  header_format)
        sheet.merge_range('I8:K8', 'INFORMACIÓN DEL CLIENTE',  header_format)
        sheet.merge_range('I9:J9', 'DOCUMENTO IDENTIDAD',  header_format)
        sheet.write(9, 8, "TIPO", header_format)
        sheet.write(9, 9, "NUMERO", header_format)
        sheet.merge_range('K9:K10', 'APELLIDOS Y NOMBRES, DENOMINACIÓN O RAZÓN SOCIAL',  header_format)
        sheet.merge_range('L8:L10', 'VALOR FACTURADO DE LA EXPORTACION',  header_format)
        sheet.merge_range('M8:M10', 'BASE IMPONIBLE DE LA OPERACION GRAVADA',  header_format)
        sheet.merge_range('N8:O9', 'IMPORTE TOTAL DE LA OPERACION EXONERADA O INAFECTA',  header_format)
        sheet.write(9, 13, "EXONERADA", header_format)
        sheet.write(9, 14, "INAFECTA", header_format)
        sheet.merge_range('P8:P10', 'ISC',  header_format)
        sheet.merge_range('Q8:Q10', 'IGV Y/O IPM',  header_format)
        sheet.merge_range('R8:R10', 'ICBPER',  header_format)
        sheet.merge_range('S8:S10', 'OTROS TRIBUTOS Y CARGOS QUE NO FORMAN PARTE DE LA BASE IMPONIBLE',  header_format)
        sheet.merge_range('T8:T10', 'IMPORTE TOTAL DEL COMPROBANTE DE PAGO',  header_format)
        sheet.merge_range('U8:U10', 'TIPO DE CAMBIO',  header_format)
        sheet.merge_range('V8:Y9', 'REFERENCIA DEL COMPROBANTE DE PAGO O DOCUMENTO ORIGINAL QUE SE MODIFICA',  header_format)
        sheet.write(9, 21, "FECHA", header_format)
        sheet.write(9, 22, "TIPO", header_format)
        sheet.write(9, 23, "SERIE", header_format)
        sheet.write(9, 24, "N° COMPROBANTE PAGO O DOCUMENTO", header_format)
        sheet.merge_range('Z8:Z10', 'MONEDA',  header_format)
        sheet.merge_range('AA8:AA10', 'EQUIVALENTE EN DOLARES AMERICANOS',  header_format)
        sheet.merge_range('AB8:AB10', 'FECHA VENCIMIENTO',  header_format)
        sheet.merge_range('AC8:AC10', 'CONDICIÓN CONTADO/CRÉDITO',  header_format)
        sheet.merge_range('AD8:AD10', 'CÓDIGO CENTRO DE COSTOS',  header_format)
        sheet.merge_range('AE8:AE10', 'CÓDIGO CENTRO DE COSTOS 2',  header_format)
        sheet.merge_range('AF8:AF10', 'CUENTA CONTABLE BASE IMPONIBLE',  header_format)
        sheet.merge_range('AG8:AG10', 'CUENTA CONTABLE ICBPER',  header_format)
        sheet.merge_range('AH8:AH10', 'CUENTA CONTABLE OTROS TRIBUTOS Y CARGOS',  header_format)
        sheet.merge_range('AI8:AI10', 'CUENTA CONTABLE TOTAL',  header_format)
        sheet.merge_range('AJ8:AJ10', 'RÉGIMEN ESPECIAL',  header_format)
        sheet.merge_range('AK8:AK10', 'PORCENTAJE RÉGIMEN ESPECIAL',  header_format)
        sheet.merge_range('AL8:AL10', 'IMPORTE RÉGIMEN ESPECIAL',  header_format)
        sheet.merge_range('AM8:AM10', 'SERIE DOCUMENTO RÉGIMEN ESPECIAL',  header_format)
        sheet.merge_range('AN8:AN10', 'NÚMERO DOCUMENTO RÉGIMEN ESPECIAL',  header_format)
        sheet.merge_range('AO8:AO10', 'FECHA DOCUMENTO RÉGIMEN ESPECIAL',  header_format)
        sheet.merge_range('AP8:AP10', 'CÓDIGO PRESUPUESTO',  header_format)
        sheet.merge_range('AQ8:AQ10', 'PORCENTAJE I.G.V.',  header_format)
        sheet.merge_range('AR8:AR10', 'GLOSA',  header_format)
        sheet.merge_range('AS8:AS10', 'MEDIO DE PAGO',  header_format)
        sheet.merge_range('AT8:AT10', 'CONDICIÓN DE PERCEPCIÓN',  header_format)
        sheet.merge_range('AU8:AU10', 'IMPORTE PARA CÁLCULO RÉGIMEN ESPECIAL',  header_format)
        sheet.merge_range('AV8:AV10', 'CUENTA CONTABLE PERCEPCIONES',  header_format)
        sheet.merge_range('AW8:AW10', 'OPERACIÓN CON TRANSFERENCIA GRATUITA',  header_format)

        # Lines
        row = 10
        for line in self.line_ids:
            sheet.write(row, 1, fields.Date.from_string(line.date).strftime('%d/%m/%Y'), base) 
            sheet.write(row, 2, fields.Date.from_string(line.due_date).strftime('%d/%m/%Y') if line.due_date else "", base)
            sheet.write(row, 3, line.document_type or "", base)
            sheet.write(row, 4, line.invoice_serie or "", base)
            sheet.write(row, 5, line.invoice_number or "", base)
            sheet.write(row, 8, line.partner_document_type or "", base)
            sheet.write(row, 9, line.partner_document_number or "", base)
            sheet.write(row, 10, line.partner_name or "", base)
            # amount
            sheet.write_number(row, 11, line.amount_exportation or 0, money)
            sheet.write_number(row, 12, line.amount_base or 0, money)
            sheet.write_number(row, 13, line.amount_exonerated or 0, money)
            sheet.write_number(row, 14, line.amount_unaffected or 0, money)
            sheet.write_number(row, 15, line.amount_isc or 0, money)
            sheet.write_number(row, 16, line.amount_igv or 0, money)
            sheet.write_number(row, 17, line.amount_icbper or 0, money)
            sheet.write_number(row, 18, line.amount_others or 0, money)
            sheet.write_number(row, 19, line.amount_total or 0, money)
            sheet.write_number(row, 20, line.currency_rate or 0, money)
            # reversed
            sheet.write(row, 21, line.reversed_date or "", base)
            sheet.write(row, 22, line.reversed_type or "", base)
            sheet.write(row, 23, line.reversed_serie or "", base)
            sheet.write(row, 24, line.reversed_number or "", base)
            # others
            sheet.write(row, 25, line.currency_name or "", base)
            if line.usd_equivalent != 0:
                sheet.write_number(row, 26, line.usd_equivalent, money)
            sheet.write(row, 27, fields.Date.from_string(line.due_date).strftime('%d/%m/%Y') if line.due_date else "", base)
            sheet.write(row, 28, line.pay_condition or "", base)
            sheet.write(row, 31, line.account_base or "", base)
            sheet.write(row, 32, line.account_icbper or "", base)
            sheet.write(row, 33, line.account_others or "", base)
            sheet.write(row, 34, line.account_total or "", base)
            sheet.write_number(row, 42, line.igv_percent or 0, money)
            sheet.write(row, 43, line.glosa or "", base)
            row += 1

        workbook.close()
        output.seek(0)

        # Attachment for download
        xlsx_data = base64.b64encode(output.read())

        attachment = self.env["ir.attachment"].create({
            "name": f"Formato Reg Ventas - {company_name} {fecha_hora}.xlsx",
            "type": "binary",
            "datas": xlsx_data,
            "res_model": self._name,
            "res_id": self.id,
            "mimetype": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        })

        return {
            "type": "ir.actions.act_url",
            "url": f"/web/content/{attachment.id}?download=true",
            "target": "self",
        }
