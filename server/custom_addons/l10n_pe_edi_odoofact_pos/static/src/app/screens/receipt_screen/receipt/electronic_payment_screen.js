/**@odoo-module **/
import { _t } from "@web/core/l10n/translation";
import { qrCodeSrc } from "@point_of_sale/utils";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { ConnectionLostError, RPCError, rpc} from "@web/core/network/rpc";
import { patch } from "@web/core/utils/patch";
import { serializeDateTime } from "@web/core/l10n/dates";
import { handleRPCError } from "@point_of_sale/app/errors/error_handlers";


patch(PaymentScreen.prototype, {
    setup() {
        super.setup(...arguments);
    },
    async _finalizeValidation() {
        var self = this;
        if (this.currentOrder.is_paid_with_cash() || this.currentOrder.get_change()) {
            this.hardwareProxy.openCashbox();
        }

        var fields = this.currentOrder.name;

        this.currentOrder.date_order = serializeDateTime(luxon.DateTime.now());
        for (const line of this.paymentLines) {
            if (!line.amount === 0) {
                this.currentOrder.remove_paymentline(line);
            }
        }

        this.pos.addPendingOrder([this.currentOrder.id]);
        this.currentOrder.state = "paid";

        this.env.services.ui.block();
        let syncOrderResult;
        try {
            // 1. Save order to server.
            syncOrderResult = await this.pos.syncAllOrders({ throw: true });
            if (!syncOrderResult) {
                return;
            }

            // 2. Invoice.
            if (this.shouldDownloadInvoice() && this.currentOrder.is_to_invoice()) {
                if (this.currentOrder.raw.account_move) {
                    await this.invoiceService.downloadPdf(this.currentOrder.raw.account_move);
                } else {
                    throw {
                        code: 401,
                        message: "Backend Invoice",
                        data: { order: this.currentOrder },
                    };
                }
            }
        } catch (error) {
            if (error instanceof ConnectionLostError) {
                this.pos.showScreen(this.nextScreen);
                Promise.reject(error);
            } else if (error instanceof RPCError) {
                this.currentOrder.state = "draft";
                handleRPCError(error, this.dialog);
            } else {
                throw error;
            }
            return error;
        } finally {
            this.env.services.ui.unblock();
        }

        // 3. Post process.
        if (
            syncOrderResult &&
            syncOrderResult.length > 0 &&
            this.currentOrder.wait_for_push_order()
        ) {
            await this.postPushOrderResolve(syncOrderResult.map((res) => res.id));
        }

        await this.afterOrderValidation(!!syncOrderResult && syncOrderResult.length > 0);
        if (
            this.currentOrder.is_to_invoice() &&
            this.pos.config.l10n_pe_edi_send_invoice
        ) {
            console.log(fields);
            await rpc("/web/dataset/call_kw/pos.order/invoice_data", {
                model: 'pos.order',
                method: 'invoice_data',
                args: [[fields]],
                kwargs: {}
            }).then(function (output) {
                if (output !== false) {
                    self.currentOrder.invoice = output;
                    self.currentOrder.invoice_number = output.invoice_number;
                    self.currentOrder.type_of_invoice_document =
                        output.type_of_invoice_document;
                    self.currentOrder.igv_percent = output.igv_percent;
                    self.currentOrder.amount_in_words = output.amount_in_words;
                    self.currentOrder.currency_name = output.currency_name;
                    self.currentOrder.authorization_message =
                        output.authorization_message;
                    self.currentOrder.control_url = output.control_url;
                    self.currentOrder.barcode = qrCodeSrc(
                        `${output.barcode}`
                    );
                    self.currentOrder.date_invoice = output.date_invoice;
                    self.currentOrder.invoice_date_due =
                        output.invoice_date_due;
                    self.pos.showScreen(self.nextScreen);
                }
            });
        } else {
            this.pos.showScreen(this.nextScreen);
        }
    }
});
