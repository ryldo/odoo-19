/** @odoo-module */
import { _t } from "@web/core/l10n/translation";
import {PosStore} from "@point_of_sale/app/store/pos_store";
import { PosOrder } from "@point_of_sale/app/models/pos_order";
import {patch} from "@web/core/utils/patch";
import { rpc } from "@web/core/network/rpc";


patch(PosStore.prototype, {
    async setup() {
        await super.setup(...arguments);
        this.invoice_journal_id = false;
    },
    // @Override
    async processServerData() {
        await super.processServerData();
        this.l10n_latam_identification_types = this.data.models["l10n_latam.identification.type"].getAll();
        this.save_l10n_latam_identification(this.l10n_latam_identification_types);
        this.l10n_latam_document = this.models["l10n_latam.document.type"].getAll();
        this.save_l10n_latam_document(this.l10n_latam_document);
        this.journals = this.models["account.journal"].getAll();        
        this.get_journals_by_id(this.journals);
    },
    get_journals_by_id(journals) {
        this.journals_by_id = {};
        for (var i = 0, len = journals.length; i < len; i++) {
            this.journals_by_id[journals[i].id] = journals[i];
        }
    },
    save_l10n_latam_identification(l10n_latam_identification_types) {
        this.l10n_latam_identification_by_id = {};
        for (var i = 0, len = l10n_latam_identification_types.length; i < len; i++) {
            var latam = l10n_latam_identification_types[i];
            this.l10n_latam_identification_by_id[latam.id] = latam;
        }
    },
    save_l10n_latam_document(l10n_latam_document) {
        this.l10n_latam_document_by_id = {};
        for (var i = 0, len = l10n_latam_document.length; i < len; i++) {
            var latam = l10n_latam_document[i];
            this.l10n_latam_document_by_id[latam.id] = latam;
        }
    },    
});
patch(PosOrder.prototype, {
    setup() {
        super.setup(...arguments);
        this.get_invoice().then(invoice => {
            this.invoice = invoice || null;
        });
        this.payment_journal_id = this.payment_journal_id;
    },
    export_for_printing(baseUrl, headerData) {
        const receipt = super.export_for_printing(...arguments);
        receipt.headerData.move = this.invoice;
        if (this.invoice) {
            receipt.invoice = this.invoice;
        }
        if (this.get_partner()) {
            receipt.partner = this.get_partner();
        }  
        return receipt;
    },

    set_invoice(invoice) {
        this.invoice = invoice;
    },
    
    get_invoice() {
        return rpc("/web/dataset/call_kw/pos.order/invoice_data", {
            model: 'pos.order',
            method: 'invoice_data',
            args: [[this.pos_reference]],
            kwargs: {}
        }).then(function (invoice) {
            return invoice;
        });
    },
});
