import xmlrpc.client
import sys

# ASCII bypass for Windows encoding
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

url = 'http://localhost:8069'
db = 'odoo_19_upgrade'
username = 'admin'
password = 'admin'

def brute_force_fix():
    try:
        common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        uid = common.authenticate(db, username, password, {})
        models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

        print("--- STEP 1: Habilitando conciliacion en cuentas CxC / CxP ---")
        accounts = models.execute_kw(db, uid, password, 'account.account', 'search_read', 
            [[('account_type', 'in', ('asset_receivable', 'liability_payable')), ('reconcile', '=', False)]], 
            {'fields': ['id', 'name']})
        
        for acc in accounts:
            print(f"Fixing account: {acc['name']}")
            models.execute_kw(db, uid, password, 'account.account', 'write', [[acc['id']], {'reconcile': True}])
        
        print(f"Total cuentas corregidas: {len(accounts)}")

        print("\n--- STEP 2: Verificando factura B 00000005 ---")
        move = models.execute_kw(db, uid, password, 'account.move', 'search_read', 
            [[('name', '=', 'B 00000005')]], {'fields': ['id', 'partner_id']})
        
        if move:
            m = move[0]
            partner_id = m['partner_id'][0] if m['partner_id'] else None
            print(f"Factura encontrada. Partner ID: {partner_id}")
            
            # Verificar si el partner tiene la cuenta correcto
            print("Verificando lineas CxC...")
            lines = models.execute_kw(db, uid, password, 'account.move.line', 'search_read', 
                [[('move_id', '=', m['id']), ('account_id.account_type', '=', 'asset_receivable')]], 
                {'fields': ['id', 'account_id', 'reconciled', 'amount_residual']})
            for l in lines:
                print(f" Linea {l['id']}: residual={l['amount_residual']}, reconciled={l['reconciled']}")
                # Forzar desconciliacion si residual > 0 pero reconciled es True (consistencia DB)
                if l['amount_residual'] > 0 and l['reconciled']:
                    print("  FORZANDO RE-ABIERTO EN DB...")
                    models.execute_kw(db, uid, password, 'account.move.line', 'write', [[l['id']], {'reconciled': False}])

        print("\n--- PROCESO COMPLETADO ---")

    except Exception as e:
        print("ERROR: " + str(e))

if __name__ == "__main__":
    brute_force_fix()
