
import re

file_path = r"C:\Users\USUARIO\Documents\meditech\med18\root\odoo\med18\backup_odoo.sql"

print("Extracting EDI Shop data...")
found_copy = False
with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if "COPY public.l10n_pe_edi_shop" in line:
            print(f"Header: {line.strip()}")
            found_copy = True
            continue
        if found_copy:
            if line.startswith("\\."):
                found_copy = False
                continue
            # Store full lines
            if "LOCAL" in line or "api.nubefact" in line:
                print(f"Data: {line.strip()}")

print("\nExtracting EDI Supplier data...")
found_copy = False
with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if "COPY public.l10n_pe_edi_supplier" in line:
            print(f"Header: {line.strip()}")
            found_copy = True
            continue
        if found_copy:
            if line.startswith("\\."):
                found_copy = False
                continue
            print(f"Data: {line.strip()}")
