
import re

sql_file = r"C:\Users\USUARIO\Documents\meditech\med18\root\odoo\med18\backup_odoo.sql"

def extract_table_data(table_name):
    print(f"\n--- Extracting {table_name} ---")
    header_pattern = f"COPY public.{table_name} \((.*?)\) FROM stdin;"
    found_table = False
    columns = []
    
    with open(sql_file, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if not found_table:
                match = re.search(header_pattern, line)
                if match:
                    columns = [c.strip() for c in match.group(1).split(",")]
                    print(f"Columns: {columns}")
                    found_table = True
            else:
                if line.startswith("\\."):
                    break
                # Only print interesting lines (shops or journals usually have few rows)
                data = line.strip().split("\t")
                row = dict(zip(columns, data))
                
                # Filtering to avoid massive output
                if table_name == "l10n_pe_edi_shop":
                    print(row)
                elif table_name == "account_journal" and row.get('type') in ['sale', 'purchase']:
                    print(f"Journal: {row.get('name')} | Code: {row.get('code')} | Type: {row.get('type')}")
                elif table_name == "res_company":
                    print(f"Company: {row.get('name')} | VAT: {row.get('vat')}")

extract_table_data("res_company")
extract_table_data("l10n_pe_edi_shop")
extract_table_data("account_journal")
