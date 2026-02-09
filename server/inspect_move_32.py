
import sys
import odoo
from odoo import api, SUPERUSER_ID
from odoo.tools import config

def inspect_move(move_id):
    config.parse_config(['-c', r'c:\Program Files\Odoo 19.0.20251210\server\odoo.conf'])
    
    try:
        registry = odoo.registry(config['db_name'])
        with registry.cursor() as cr:
            env = api.Environment(cr, SUPERUSER_ID, {})
            move = env['account.move'].browse(move_id)
            if not move.exists():
                print(f"Move {move_id} not found.")
                return

            print(f"--- Move {move.id} Details ---")
            print(f"Name: '{move.name}'")
            print(f"Ref: '{move.ref}'")
            print(f"State: '{move.state}'")
            print(f"Move Type: '{move.move_type}'")
            print(f"Journal: '{move.journal_id.name}' (ID: {move.journal_id.id}, Use Docs: {move.journal_id.l10n_latam_use_documents})")
            print(f"Partner: '{move.partner_id.name}'")
            print(f"Doc Type: '{move.l10n_latam_document_type_id.name}' (Code: {move.l10n_latam_document_type_id.code})")
            print(f"Doc Number: '{move.l10n_latam_document_number}'")
            print(f"Manual Doc Number: {move.l10n_latam_manual_document_number}")
            print(f"Latam Use Docs: {move.l10n_latam_use_documents}")
            
            # Check if it satisfies the condition of the error
            validated_invoices = move.filtered(lambda x: x.l10n_latam_use_documents and x.state == 'posted') # Wait, maybe it's being called during posting?
            # The constraint is on 'state' and 'l10n_latam_document_type_id'
            
            # Recompute and see what happens
            move._compute_l10n_latam_document_number()
            print(f"Recalculated Doc Number (computed): '{move.l10n_latam_document_number}'")
            
            # Check if name contains spaces
            if move.name and " " in move.name:
                prefix, number = move.name.split(" ", 1)
                print(f"Split from name -> Prefix: '{prefix}', Number: '{number}'")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    inspect_move(32)
