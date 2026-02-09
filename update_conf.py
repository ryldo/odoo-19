import os

conf_path = r"c:\Program Files\Odoo 19.0.20251210\server\odoo.conf"
bin_path = r"c:\Program Files\Odoo 19.0.20251210\thirdparty"

if os.path.exists(conf_path):
    with open(conf_path, 'r') as f:
        lines = f.readlines()
    
    # Check if bin_path already exists
    exists = False
    for i, line in enumerate(lines):
        if line.startswith('bin_path ='):
            lines[i] = f'bin_path = {bin_path}\n'
            exists = True
            break
    
    if not exists:
        # Add it to the [options] section
        for i, line in enumerate(lines):
            if line.strip() == '[options]':
                lines.insert(i+1, f'bin_path = {bin_path}\n')
                exists = True
                break
    
    if not exists:
        lines.append(f'bin_path = {bin_path}\n')

    with open(conf_path, 'w') as f:
        f.writelines(lines)
    print("SUCCESS: odoo.conf updated with bin_path")
else:
    print("ERROR: odoo.conf not found")
