/** @odoo-module **/

import { Chatter } from "@mail/chatter/web_portal/chatter";
import { patch } from "@web/core/utils/patch";
import { useService } from "@web/core/utils/hooks";

patch(Chatter.prototype, {
    setup() {
        super.setup(...arguments);
        this.action = useService("action");
    },

    async onClickWhatsapp() {
        // En un módulo simplificado, abriremos un asistente para seleccionar plantilla
        // o enviaremos un mensaje de prueba si estamos en un modelo compatible.
        this.action.doAction({
            type: "ir.actions.act_window",
            name: "Send WhatsApp Message",
            res_model: "whatsapp.composer",
            view_mode: "form",
            views: [[false, "form"]],
            target: "new",
            context: {
                default_res_model: this.props.threadModel,
                default_res_id: this.props.threadId,
            },
        });
    },
});
