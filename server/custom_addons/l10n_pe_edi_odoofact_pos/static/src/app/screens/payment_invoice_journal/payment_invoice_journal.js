/** @odoo-module */

import { Component } from "@odoo/owl";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { usePos } from "@point_of_sale/app/store/pos_hook";
import { patch } from "@web/core/utils/patch";


export class PaymentInvoiceJournal extends Component {
    static template = "l10n_pe_edi_odoofact_pos.PaymentInvoiceJournal";
    static props = {
        paymentInvoiceJournal: { type: Object, optional: true },
    };
    
    setup() {
        this.pos = usePos();
        this.name = this.props.paymentInvoiceJournal.name || this.props.paymentInvoiceJournal._raw?.name;
    }
    get isSelected() {
        const selectedOrder = this.pos.get_order();
        if (
            this.props.paymentInvoiceJournal.id === selectedOrder.payment_journal_id
        ) {
            return true;
        }
        return false;
    }
    async setJournal(event) {
        const selectedOrder = this.pos.get_order();
        selectedOrder.payment_journal_id = event.id;
        // selectedOrder.invoice_journal_id = event.id; // Añadir esta línea para pasar el valor a invoice_journal_id
    }
}
patch(PaymentScreen, {
    components: { ...PaymentScreen.components, PaymentInvoiceJournal },
});