
import sys
import os

# Set custom addons path
custom_path = r"C:\Program Files\Odoo 19.0.20251210\server\custom_addons"
sys.path.append(custom_path)
sys.path.append(r"C:\Program Files\Odoo 19.0.20251210\server")

try:
    import odoo.addons.l10n_pe_edi_odoofact
    print("Successfully imported l10n_pe_edi_odoofact")
except Exception as e:
    print(f"Error importing: {e}")

try:
    # Check if we can find it in the manifest
    manifest_path = os.path.join(custom_path, 'l10n_pe_edi_odoofact', '__manifest__.py')
    if os.path.exists(manifest_path):
        print(f"Manifest found at {manifest_path}")
        with open(manifest_path, 'r') as f:
            print(f"Manifest content starts with: {f.read(100)}")
except Exception as e:
    print(f"Error reading manifest: {e}")
