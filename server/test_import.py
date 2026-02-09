
import sys
import os

# Añadir el path del servidor de Odoo
sys.path.append(os.getcwd())

try:
    from odoo.osv import expression
    print("Import odoo.osv.expression: OK")
except Exception as e:
    print(f"Import odoo.osv.expression: FAILED ({e})")

try:
    from odoo.tools import SQL
    print("Import odoo.tools.SQL: OK")
except Exception as e:
    print(f"Import odoo.tools.SQL: FAILED ({e})")
