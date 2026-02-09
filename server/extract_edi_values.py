
import re

sql_file = r"C:\Users\USUARIO\Documents\meditech\med18\root\odoo\med18\backup_odoo.sql"

def extract_edi_config():
    header_pattern = r"COPY public.l10n_pe_edi_shop \((.*?)\) FROM stdin;"
    found_table = False
    columns = []
    
    with open(sql_file, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if not found_table:
                match = re.search(header_pattern, line)
                if match:
                    columns = [c.strip() for c in match.group(1).split(",")]
                    found_table = True
            else:
                if line.startswith("\\."):
                    break
                data = line.strip().split("\t")
                row = dict(zip(columns, data))
                
                # Print only the vital info
                name = row.get('name', 'N/A')
                url = row.get('l10n_pe_edi_ose_url', 'N/A')
                token = row.get('l10n_pe_edi_ose_token', 'N/A')
                code = row.get('code', 'N/A')
                
                if url != '\\N':
                    print(f"SHOP_START")
                    print(f"NAME: {name}")
                    print(f"CODE: {code}")
                    print(f"URL: {url}")
                    print(f"TOKEN: {token}")
                    print(f"SHOP_END")

extract_edi_config()
