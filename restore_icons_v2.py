import psycopg2
import json

try:
    conn = psycopg2.connect(
        dbname="upgrade",
        user="openpg",
        password="openpgpwd",
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()
    
    # En Odoo 19, los campos traducibles son JSONB. 
    # La estructura es {"en_US": "Name", "es_PE": "Nombre"}
    
    print("Corrigiendo iconos en ir_ui_menu...")
    
    # Buscamos por la clave 'en_US' que es la base
    cur.execute("""
        UPDATE ir_ui_menu 
        SET web_icon = 'calendar,static/description/icon.png',
            web_icon_data = NULL
        WHERE name->>'en_US' = 'Calendar';
    """)
    print(f"Calendario actualizado: {cur.rowcount} filas.")
    
    cur.execute("""
        UPDATE ir_ui_menu 
        SET web_icon = 'contacts,static/description/icon.png',
            web_icon_data = NULL
        WHERE name->>'en_US' = 'Contacts';
    """)
    print(f"Contactos actualizado: {cur.rowcount} filas.")

    # Resetear web_icon_data para todos los que tienen web_icon para forzar recarga
    cur.execute("UPDATE ir_ui_menu SET web_icon_data = NULL WHERE web_icon IS NOT NULL;")
    
    conn.commit()
    cur.close()
    conn.close()

except Exception as e:
    print(f"Error: {e}")
