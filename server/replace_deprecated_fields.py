import os
import re

root_dir = r"C:\Program Files\Odoo 19.0.20251210\server\custom_addons"

for root, dirs, files in os.walk(root_dir):
    for file in files:
        if file.endswith('.xml') or file.endswith('.py'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Replace ('deprecated', '=', False) with ('active', '=', True)
            new_content = content.replace("('deprecated', '=', False)", "('active', '=', True)")
            new_content = new_content.replace('("deprecated", "=", False)', '("active", "=", True)')
            new_content = new_content.replace("'deprecated': False", "'active': True")
            
            # Case where it's just 'deprecated' in a domain or list
            # new_content = re.sub(r"(['\"])deprecated(['\"])", r"\1active\2", new_content)
            
            if new_content != content:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"✓ Updated {path}")
