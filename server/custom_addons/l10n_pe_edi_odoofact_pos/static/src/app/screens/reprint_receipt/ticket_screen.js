import { _t } from "@web/core/l10n/translation";
import { TicketScreen } from "@point_of_sale/app/screens/ticket_screen/ticket_screen";
import { patch } from "@web/core/utils/patch";

patch(TicketScreen.prototype, {

    /**
     * @override
     * Add two search fields.
     */
    _getSearchFields() {
        return Object.assign({}, super._getSearchFields(...arguments), {
            INVOICE_NUMBER: {
                repr: (order) => order.account_move.name,
                displayName: _t("Invoice Number"),
                modelField: "account_move_name",
            },
        });
    },
});
