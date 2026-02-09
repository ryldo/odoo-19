###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################

import base64

import requests

from odoo import api, models


class AccountMoveSend(models.AbstractModel):
    _inherit = "account.move.send"

    @api.model
    def _get_invoice_extra_attachments(self, move):
        """
        Sobrescribimos este método para incluir el XML de la factura electrónica
        en el wizard de envío y en el correo electrónico.
        """
        res = super()._get_invoice_extra_attachments(move)
        if move.l10n_pe_edi_request_id.link_xml:
            # Buscamos si ya existe el adjunto para evitar duplicados
            attachment_name = f"{move.name}.xml"
            xml_attachment = self.env["ir.attachment"].search(
                [
                    ("res_model", "=", move._name),
                    ("res_id", "=", move.id),
                    ("name", "=", attachment_name),
                ],
                limit=1,
            )

            if not xml_attachment:
                try:
                    # Descargamos el XML desde el enlace del proveedor PSE/OSE (OdooFact/Nubefact)
                    r = requests.get(move.l10n_pe_edi_request_id.link_xml, timeout=10)
                    if r.status_code == 200:
                        xml_attachment = self.env["ir.attachment"].create(
                            {
                                "name": attachment_name,
                                "raw": r.content,
                                "res_model": move._name,
                                "res_id": move.id,
                                "mimetype": "application/xml",
                            }
                        )
                except Exception:
                    # Si falla la descarga, simplemente no lo adjuntamos para no bloquear el wizard
                    pass

            if xml_attachment:
                res |= xml_attachment
        return res
