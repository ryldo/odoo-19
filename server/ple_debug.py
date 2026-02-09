import sys
import os

server_path = r"c:\Program Files\Odoo 19.0.20251210\server"
if server_path not in sys.path:
    sys.path.append(server_path)

import odoo

def check_ple_data():
    odoo.tools.config.parse_config(['-c', 'c:/Program Files/Odoo 19.0.20251210/server/odoo.conf'])
    registry = odoo.modules.registry.Registry.new('upgrade')
    with registry.cursor() as cr:
        env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
        
        # Check module state
        module = env['ir.module.module'].search([('name', '=', 'l10n_pe_ple_sale_purchase')])
        print(f"Module l10n_pe_ple_sale_purchase state: {module.state if module else 'NOT FOUND'}")
        
        # Check report types
        report_types = env['l10n_pe.ple.report.type'].search([])
        print(f"Report Types found: {len(report_types)}")
        for rt in report_types:
            print(f" - {rt.name} (Code: {rt.code_ids.mapped('code')})")

        # Check if data XML is loaded? 
        # We can check ir.model.data
        data_refs = env['ir.model.data'].search([('module', '=', 'l10n_pe_ple_sale_purchase'), ('model', '=', 'l10n_pe.ple.report.type')])
        print(f"XML Data Refs found: {len(data_refs)}")

if __name__ == "__main__":
    check_ple_data()
