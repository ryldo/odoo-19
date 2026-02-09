
import re
import json

sql_file = r"C:\Users\USUARIO\Documents\meditech\med18\root\odoo\med18\backup_odoo.sql"

def extract_journal_config():
    header_pattern = r"COPY public.account_journal \((.*?)\) FROM stdin;"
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
                
                if row.get('type') == 'sale':
                    name = row.get('name', 'N/A')
                    code = row.get('code', 'N/A')
                    # Convert jsonb name if possible
                    try:
                        name_dict = json.loads(name)
                        name = name_dict.get('es_PE', name_dict.get('en_US', name))
                    except:
                        pass
                    print(f"JOURNAL_START")
                    print(f"NAME: {name}")
                    print(f"CODE: {code}")
                    print(f"JOURNAL_END")

extract_journal_config()
