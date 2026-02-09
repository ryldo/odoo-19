
import subprocess
import os

odoo_bin = r"C:\Program Files\Odoo 19.0.20251210\server\odoo-bin"
python_exe = r"C:\Program Files\Odoo 19.0.20251210\python\python.exe"
config = r"C:\Program Files\Odoo 19.0.20251210\server\odoo.conf"
db = "upgrade"

cmd = [python_exe, odoo_bin, "-c", config, "-d", db, "-u", "l10n_pe_edi_odoofact", "--stop-after-init"]

print(f"Running command: {' '.join(cmd)}")
try:
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    print("STDOUT:")
    print(result.stdout)
    print("STDERR:")
    print(result.stderr)
    print(f"Exit code: {result.returncode}")
except Exception as e:
    print(f"Error: {e}")
