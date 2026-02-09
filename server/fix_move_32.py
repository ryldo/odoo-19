
import odoo
from odoo import api, SUPERUSER_ID
from odoo.tools import config
import sys

def inspect_move(move_id):
    config.parse_config(['-c', r'c:\Program Files\Odoo 19.0.20251210\server\odoo.conf'])
    odoo.api.Environment.manage()
    registry = odoo.modules.registry.Registry(config['db_name'])
    
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        move = env['account.move'].browse(move_id)
        if not move.exists():
            print(f"Move {move_id} not found.")
            return

        print(f"--- Move {move.id} Internal State ---")
        print(f"name: {move.name}")
        print(f"state: {move.state}")
        print(f"l10n_latam_document_type_id: {move.l10n_latam_document_type_id.code} - {move.l10n_latam_document_type_id.name}")
        print(f"l10n_latam_document_number: {move.l10n_latam_document_number}")
        print(f"l10n_latam_manual_document_number: {move.l10n_latam_manual_document_number}")
        print(f"journal_id.l10n_latam_use_documents: {move.journal_id.l10n_latam_use_documents}")
        
        # Simulate what the UI does: Write to l10n_latam_document_number
        print("\n--- Simulating writing 'F001-00000012' ---")
        move.write({'l10n_latam_document_number': 'F001-00000012'})
        print(f"Post-Write name: {move.name}")
        print(f"Post-Write l10n_latam_document_number: {move.l10n_latam_document_number}")
        
        if not move.name or move.name == '/':
            print("ALERT: name is STILL empty or '/' after write!")
        
        cr.commit() # Actually try to save it for the user if it works
        print("Commit performed.")

if __name__ == "__main__":
    inspect_move(32)
