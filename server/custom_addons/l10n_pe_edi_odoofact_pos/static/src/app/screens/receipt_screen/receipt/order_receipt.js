/** @odoo-module */
import { OrderReceipt } from "@point_of_sale/app/screens/receipt_screen/receipt/order_receipt";
import { ReceiptHeader } from "@point_of_sale/app/screens/receipt_screen/receipt/receipt_header/receipt_header";
import { patch } from "@web/core/utils/patch";

patch(OrderReceipt.prototype, {
    setup(){
        super.setup();
        this.receipt = this.env.services.pos.get_order();
    },

    removeCurrencySymbol(value) {
        return value.replace(/S\/\s*/, '');
    }
});

patch(ReceiptHeader.prototype, {
    setup(){
        super.setup();
        this.receipt = this.env.services.pos.get_order();
    },
    
});
