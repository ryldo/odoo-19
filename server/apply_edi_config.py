
import os
import sys

# Add Odoo server to path
sys.path.append(r"C:\Program Files\Odoo 19.0.20251210\server")
import odoo
from odoo.tools import config

def apply_config():
    config.parse_config(['--config', r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf"])
    db_name = "upgrade"
    
    # URL and Token extracted from backup
    NUBEFACT_URL = "https://api.nubefact.com/api/v1/292c4df1-1bfb-423e-855b-e807342b330a"
    NUBEFACT_TOKEN = "65727c5bdbec46f7b77fc9999615a7353a4dbb2dc6544d0faf6f9d942bf9d8e8"
    
    registry = odoo.modules.registry.Registry(db_name)
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        
        # 1. Update/Create EDI Shop
        shop = env['l10n_pe_edi.shop'].search([('code', '=', '0000')], limit=1)
        if not shop:
            shop = env['l10n_pe_edi.shop'].create({
                'name': 'Local Principal',
                'code': '0000',
            })
        
        shop.write({
            'l10n_pe_edi_ose_url': NUBEFACT_URL,
            'l10n_pe_edi_ose_token': NUBEFACT_TOKEN,
            'send_email': True
        })
        print(f"Update Shop: {shop.name} with URL and Token.")
        
        # 2. Get OdooFact OSE Supplier ID
        ose_supplier = env['l10n_pe_edi.supplier'].search([('code', '=', 'odoofact')], limit=1)
        if not ose_supplier:
            # If not found, maybe it's under a different code or needs to be selected in company
            print("OSE Supplier 'odoofact' not found in l10n_pe_edi.supplier. Checking company...")
        
        company = env.company
        if ose_supplier:
            company.write({'l10n_pe_edi_ose_id': ose_supplier.id})
            print(f"Set OSE Supplier to {ose_supplier.name} for company {company.name}")

        cr.commit()
    print("Configuration applied successfully.")

if __name__ == "__main__":
    apply_config()
