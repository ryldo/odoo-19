import shutil
import os
from odoo import api, SUPERUSER_ID

def fix_pdf_path(env):
    path = r"c:\Program Files\Odoo 19.0.20251210\thirdparty\wkhtmltopdf.exe"
    if os.path.exists(path):
        env['ir.config_parameter'].sudo().set_param('webkit_path', path)
        print(f"SUCCESS: webkit_path set to {path}")
    else:
        print(f"ERROR: File not found at {path}")

if __name__ == "__main__":
    # This part depends on how we call it, but since we use odoo-bin shell -e, 
    # the 'env' variable is usually available in the context.
    pass
