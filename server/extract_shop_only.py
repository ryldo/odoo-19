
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
                data = line.strip().split("\t")
                row = dict(zip(columns, data))
                print(row)

extract_table_data("l10n_pe_edi_shop")
