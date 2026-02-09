import os
import re

modules_path = r"C:\Program Files\Odoo 19.0.20251210\server\custom_addons"
modules_to_fix = [
    'web_enterprise',
    'web_mobile',
    'mail_enterprise',
    'account_accountant',
    'account_statement_reports'
]

for module in modules_to_fix:
    manifest_path = os.path.join(modules_path, module, '__manifest__.py')
    if os.path.exists(manifest_path):
        with open(manifest_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Actualizar versión a 1.0 (siguiendo el estándar de Odoo 19 para módulos base)
        content = re.sub(r"'version':\s*['\"].*?['\"]", "'version': '1.0'", content)
        
        # Añadir autor si falta o actualizarlo
        if "'author'" in content:
            content = re.sub(r"'author':\s*['\"].*?['\"]", "'author': 'Odoo S.A.'", content)
        else:
            # Insertar autor antes de la licencia o al final
            if "'license'" in content:
                content = content.replace("'license'", "'author': 'Odoo S.A.',\n    'license'")
            else:
                content = content.rstrip().rstrip('}') + ",\n    'author': 'Odoo S.A.',\n}"
        
        with open(manifest_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ Fixed manifest for {module}")
    else:
        print(f"⚠ Manifest not found for {module}")
