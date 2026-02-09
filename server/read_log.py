
import os

log_path = r"c:\program files\odoo 19.0.20251210\server\odoo.log"

def read_last_lines(filename, n=100):
    try:
        with open(filename, 'rb') as f:
            f.seek(0, os.SEEK_END)
            end_pos = f.tell()
            pos = end_pos
            line_count = 0
            while pos > 0 and line_count < n:
                pos -= 1
                f.seek(pos, os.SEEK_SET)
                if f.read(1) == b'\n':
                    line_count += 1
            
            f.seek(pos if pos == 0 else pos + 1, os.SEEK_SET)
            content = f.read().decode('utf-8', errors='replace')
            print(content)
    except Exception as e:
        print(f"Error reading log: {e}")

if __name__ == "__main__":
    read_last_lines(log_path, 200)
