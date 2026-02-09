
import subprocess
import os

odoo_bin = r"C:\Program Files\Odoo 19.0.20251210\server\odoo-bin"
python_exe = r"C:\Program Files\Odoo 19.0.20251210\python\python.exe"
config = r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf"
db = "upgrade"

# Try to install ONLY the most basic one first
cmd = [python_exe, odoo_bin, "-c", config, "-d", db, "-i", "l10n_pe_edi_catalog", "--stop-after-init"]

print(f"Running command: {' '.join(cmd)}")
try:
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in process.stdout:
        if "ERROR" in line or "Traceback" in line:
            print(line.strip())
        elif "INFO" in line and ("l10n_pe" in line or "Loading" in line):
            print(line.strip())
    
    process.wait()
    print(f"Exit code: {process.returncode}")
except Exception as e:
    print(f"Error: {e}")
