import xmlrpc.client

url = 'http://localhost:8069'
db = 'odoo_19_upgrade'
username = 'admin'
password = 'admin'

def debug_reconciliation_list():
    try:
        common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        uid = common.authenticate(db, username, password, {})
        models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

        # 1. Buscar la línea de banco de S/ 350
        st_line = models.execute_kw(db, uid, password, 'account.bank.statement.line', 'search_read', [
            [('amount', '=', 350.0), ('date', '=', '2026-02-04')]
        ], {'fields': ['id', 'partner_id', 'journal_id', 'company_id']})

        if not st_line:
            print("Línea de banco S/ 350 no encontrada.")
            return

        line = st_line[0]
        print(f"Línea de Banco: {line['id']} | Partner: {line['partner_id']} | Company: {line['company_id']}")

        # 2. Buscar la factura B 00000005
        invoice = models.execute_kw(db, uid, password, 'account.move', 'search_read', [
            [('name', '=', 'B 00000005')]
        ], {'fields': ['id', 'state', 'payment_state', 'company_id']})

        if not invoice:
            print("Factura B 00000005 no encontrada.")
            return
        
        inv = invoice[0]
        print(f"Factura: {inv['name']} | Estado: {inv['state']} | Pago: {inv['payment_state']}")

        # Obtener las líneas de diario de la factura (CXC)
        aml_lines = models.execute_kw(db, uid, password, 'account.move.line', 'search_read', [
            [('move_id', '=', inv['id']), ('account_id.account_type', '=', 'asset_receivable')]
        ], {'fields': ['id', 'account_id', 'reconciled', 'company_id', 'amount_residual']})

        for aml in aml_lines:
            print(f"\n--- Analizando AML ID {aml['id']} ---")
            print(f"  Cuenta: {aml['account_id'][1]}")
            print(f"  Conciliado: {aml['reconciled']}")
            print(f"  Saldo Residual: {aml['amount_residual']}")
            
            # Verificar si cumple el dominio de _get_default_amls_matching_domain
            # Dominios típicos:
            # 1. Misma compañía o hijo
            # 2. reconciled = False
            # 3. state = posted
            # 4. account_id en cuentas conciliables
            
            acc_id = aml['account_id'][0]
            acc_data = models.execute_kw(db, uid, password, 'account.account', 'read', [acc_id], {'fields': ['reconcile']})[0]
            print(f"  ¿Cuenta es conciliable (check)? {acc_data['reconcile']}")
            
            # Buscar por qué el widget no la vería
            if not acc_data['reconcile']:
                print("  !! ERROR: La cuenta contable no tiene activado 'Permitir conciliación'.")
            if aml['reconciled']:
                print("  !! ERROR: La línea ya está marcada como conciliada en DB.")

    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    debug_reconciliation_list()
