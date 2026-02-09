import xmlrpc.client
import sys

# Forzar salida en ASCII para evitar problemas de codificación en el terminal
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

url = 'http://localhost:8069'
db = 'odoo_19_upgrade'
username = 'admin'
password = 'admin'

def simple_check():
    try:
        common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        uid = common.authenticate(db, username, password, {})
        models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

        inv_name = 'B 00000005'
        print("CHECKING " + inv_name)
        
        move = models.execute_kw(db, uid, password, 'account.move', 'search_read', 
            [[('name', '=', inv_name)]], {'fields': ['id', 'state', 'payment_state']})
        
        if not move:
            print("NOT FOUND")
            return
            
        m = move[0]
        print(f"ID: {m['id']} STATE: {m['state']} PAY: {m['payment_state']}")
        
        lines = models.execute_kw(db, uid, password, 'account.move.line', 'search_read', 
            [[('move_id', '=', m['id']), ('account_id.account_type', '=', 'asset_receivable')]], 
            {'fields': ['id', 'account_id', 'reconciled', 'amount_residual']})
            
        for l in lines:
            print(f"AML: {l['id']} RECONCILED: {l['reconciled']} RESIDUAL: {l['amount_residual']}")
            acc = models.execute_kw(db, uid, password, 'account.account', 'read', [l['account_id'][0]], {'fields': ['name', 'reconcile']})[0]
            print(f"ACCOUNT: {acc['name']} RECONCILE_CHECK: {acc['reconcile']}")
            
    except Exception as e:
        print("ERROR: " + str(e))

if __name__ == "__main__":
    simple_check()
