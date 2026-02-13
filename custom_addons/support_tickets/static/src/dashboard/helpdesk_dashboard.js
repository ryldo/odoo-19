/** @odoo-module **/

import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { Component, onWillStart, useState } from "@odoo/owl";

export class HelpdeskDashboard extends Component {
    static template = "support_tickets.HelpdeskDashboard";

    setup() {
        this.action = useService("action");
        this.orm = useService("orm");
        this.state = useState({
            stats: null,
        });

        onWillStart(async () => {
            await this.loadStats();
        });
    }

    async loadStats() {
        const data = await this.orm.call(
            "support.ticket",
            "get_helpdesk_dashboard_stats",
            [],
            {}
        );
        this.state.stats = data;
    }

    openTickets(filter) {
        let domain = [['stage_id.is_close', '=', false]];
        let title = "Mis Tickets Abiertos";

        if (filter === 'urgent') {
            domain.push(['priority', '=', '3']);
            title = "Tickets Urgentes";
        } else if (filter === 'high') {
            domain.push(['priority', 'in', ['2', '3']]);
            title = "Tickets de Alta Prioridad";
        }

        this.action.doAction({
            type: "ir.actions.act_window",
            name: title,
            res_model: "support.ticket",
            view_mode: "list,form",
            views: [[false, "list"], [false, "form"]],
            domain: domain,
            target: "current",
        });
    }
}

registry.category("actions").add("helpdesk_dashboard", HelpdeskDashboard);
