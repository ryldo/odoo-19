/** @odoo-module **/

import { ListRenderer } from "@web/views/list/list_renderer";
import { Component, onWillStart, useState } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

/**
 * WhatsApp Message Dashboard Component
 * Displays comprehensive statistics for WhatsApp messages
 * Compatible with Odoo 19 Community Edition
 */
export class WhatsAppMessageDashboard extends Component {
    static template = "whatsapp_community.WhatsAppMessageDashboard";

    setup() {
        this.orm = useService("orm");
        this.state = useState({
            stats: {
                total: 0,
                outgoing: 0,
                sent: 0,
                delivered: 0,
                read: 0,
                error: 0,
                inbound: 0,
                successRate: 0,
                readRate: 0
            },
            loading: true
        });

        onWillStart(async () => {
            await this.loadStats();
        });
    }

    /**
     * Load message statistics from the database
     */
    async loadStats() {
        try {
            this.state.loading = true;

            const result = await this.orm.readGroup(
                "whatsapp.message",
                [],
                ['state'],
                ['state']
            );

            let stats = {
                total: 0,
                outgoing: 0,
                sent: 0,
                delivered: 0,
                read: 0,
                error: 0,
                inbound: 0,
                successRate: 0,
                readRate: 0
            };

            // Process results
            result.forEach(row => {
                const count = row.state_count;
                stats.total += count;

                switch (row.state) {
                    case 'outgoing':
                        stats.outgoing += count;
                        break;
                    case 'sent':
                        stats.sent += count;
                        break;
                    case 'delivered':
                        stats.delivered += count;
                        break;
                    case 'read':
                        stats.read += count;
                        break;
                    case 'error':
                        stats.error += count;
                        break;
                    case 'inbound':
                        stats.inbound += count;
                        break;
                }
            });

            // Calculate rates
            const totalSent = stats.sent + stats.delivered + stats.read + stats.error;
            if (totalSent > 0) {
                const successful = stats.sent + stats.delivered + stats.read;
                stats.successRate = Math.round((successful / totalSent) * 100);
                stats.readRate = Math.round((stats.read / totalSent) * 100);
            }

            this.state.stats = stats;
        } catch (error) {
            console.error("Error loading WhatsApp statistics:", error);
        } finally {
            this.state.loading = false;
        }
    }

    /**
     * Refresh statistics
     */
    async onRefresh() {
        await this.loadStats();
    }
}

import { patch } from "@web/core/utils/patch";

/**
 * Patch ListRenderer to show dashboard only for whatsapp.message model
 */
patch(ListRenderer.prototype, {
    setup() {
        super.setup();
        this.displayWhatsAppDashboard = this.props.list.model.resModel === "whatsapp.message";
    },
});

/**
 * Add WhatsAppMessageDashboard to ListRenderer components
 */
export const whatsappListRendererPatch = {
    components: {
        ...ListRenderer.components,
        WhatsAppMessageDashboard,
    },
};

patch(ListRenderer, whatsappListRendererPatch);

