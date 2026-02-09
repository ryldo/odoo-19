
from odoo import api, SUPERUSER_ID

def list_tables(env):
    print('-- TABLAS DEL MÓDULO COMBUSTIBLE --')
    env.cr.execute("SELECT table_name FROM information_schema.tables WHERE (table_name LIKE 'fuel_%' OR table_name LIKE 'combustible_%') AND table_schema = 'public' ORDER BY table_name")
    for r in env.cr.fetchall():
        print(f"-> {r[0]}")

    print('\n-- TABLAS RELACIONADAS (MAESTROS OE) --')
    related = ['res_users', 'res_partner', 'product_product', 'product_template', 'stock_location', 'stock_move', 'stock_scrap', 'hr_employee']
    env.cr.execute("SELECT table_name FROM information_schema.tables WHERE table_name IN %s AND table_schema = 'public' ORDER BY table_name", (tuple(related),))
    for r in env.cr.fetchall():
        print(f"-> {r[0]}")

    print('\n-- RESUMEN TOTAL --')
    env.cr.execute("SELECT count(*) FROM information_schema.tables WHERE table_schema = 'public'")
    total = env.cr.fetchone()[0]
    print(f"Total de tablas en la base de datos: {total}")

if __name__ == '__main__':
    # Este script se ejecutará dentro del entorno de Odoo shell si se pasa como argumento o se redirige
    list_tables(env)
