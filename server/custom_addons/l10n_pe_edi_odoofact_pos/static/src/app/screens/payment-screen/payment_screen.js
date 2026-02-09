/** @odoo-module */

import { _t } from "@web/core/l10n/translation";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
// import { ErrorPopup } from "@point_of_sale/app/errors/popups/error_popup";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { patch } from "@web/core/utils/patch";

patch(PaymentScreen.prototype, {
    setup() {
        super.setup();
        this.pos.company.l10n_pe_edi_ose = null;
        if (this.pos.config.auto_check_invoice) {
            this.currentOrder.set_to_invoice(true);
        }
    },    
    
    
    async _postPushOrderResolve(order, order_server_ids) {
        try {
            if (order.is_to_invoice() && this.pos.config.l10n_pe_edi_send_invoice) {
                const result = await this.orm.call(
                    "pos.order",
                    "get_moves",
                    [order_server_ids]
                ).then(function (invoice) {
                    return invoice;
                });
                order.set_invoice(result[0].invoice || null);
            }
        } catch {
            // FIXME this doesn't seem correct but is equivalent to return in finally which we had before.
        }
        return super._postPushOrderResolve(...arguments);
    },
    async validateOrder(isForceValidate) {
        if (this.currentOrder && this.pos.config.l10n_pe_edi_send_invoice) {
            const client = this.currentOrder.get_partner();
            const order = this.currentOrder;
            let type_document;
            
            const selectedJournal = this.pos.config.invoice_journal_ids.find(journal => journal.id === order.payment_journal_id);
            this.currentOrder.update({ invoice_journal_id: this.pos.get_order().payment_journal_id });
    
            if (selectedJournal) {
                type_document = selectedJournal.l10n_latam_document_type_id.code;
            }
    
            if (!type_document) {
                this.dialog.add(AlertDialog, {
                    title: _t("ALERT"),
                    body: _t("Please select a Document type."),
                });
                return false;
            }
    
            if (client) {
                var type_identification = client.l10n_latam_identification_type_id.l10n_pe_vat_code;
                if (!type_identification) {
                    this.dialog.add(AlertDialog, {
                        title: _t("ALERT"),
                        body: _t("Select the Identification type of the client: ") + client.name,
                    });
                    return false;
                }
    
                if (type_document === "03") {
                    if (type_identification !== "1") {
                        this.dialog.add(AlertDialog, {
                            title: _t("ALERT"),
                            body: _t("The document type 'Ballot' is valid only for clients with valid DNI."),
                        });
                        return false;
                    }
                    if (client.vat.length !== 8) {
                        const errorMessage = _t("The DNI of the client: ") + client.name + _t(", is not valid.");
                        this.dialog.add(AlertDialog, {
                            title: _t("ALERT"),
                            body: errorMessage,
                        });
                        return false;
                    }
                }
    
                if (type_document === "01") {
                    if (type_identification !== "6") {
                        this.dialog.add(AlertDialog, {
                            title: _t("ALERT"),
                            body: _t("The document type 'Invoice' is valid only for clients with valid RUC."),
                        });
                        return false;
                    }
                    if (client.vat.length !== 11) {
                        this.dialog.add(AlertDialog, {
                            title: _t("ALERT"),
                            body: _t("The RUC of the client: ") + client.name + _t(", is not valid."),
                        });
                        return false;
                    }
                }
            }
        }
    
        // Llamada al método padre para la validación de orden estándar
        return await super.validateOrder(...arguments);
    },
});