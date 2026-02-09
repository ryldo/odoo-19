
import os

log_path = r"c:\program files\odoo 19.0.20251210\server\odoo.log"

def grep_log_errors(filename, context=5):
    try:
        with open(filename, 'r', encoding='utf-8', errors='replace') as f:
            lines = f.readlines()
            
        found = False
        for i, line in enumerate(lines):
            if "CRITICAL" in line or "ERROR" in line:
                # Print context
                start = max(0, i - context)
                end = min(len(lines), i + context + 1)
                print(f"--- MATCH at line {i} ---")
                for j in range(start, end):
                    print(lines[j].strip())
                found = True
        
        if not found:
            print("No ERROR or CRITICAL found in the entire log.")
            # Print last 20 lines just in case
            print("--- LAST 20 LINES ---")
            for line in lines[-20:]:
                print(line.strip())
            
    except Exception as e:
        print(f"Error reading log: {e}")

if __name__ == "__main__":
    grep_log_errors(log_path)
