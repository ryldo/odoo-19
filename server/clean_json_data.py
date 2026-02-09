#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import psycopg2
import json

# Conectar a la base de datos
conn = psycopg2.connect(
    host="localhost",
    database="med18_migrated",
    user="openpg",
    password="openpgpwd"
)

cur = conn.cursor()

print("Limpiando datos JSON corruptos...")

# Buscar y limpiar campos JSON problemáticos en ir_config_parameter
try:
    cur.execute("""
        SELECT id, key, value 
        FROM ir_config_parameter 
        WHERE value IS NOT NULL
    """)
    
    rows = cur.fetchall()
    fixed_count = 0
    
    for row in rows:
        id_val, key, value = row
        if value and isinstance(value, str):
            # Intentar parsear como JSON
            try:
                json.loads(value)
            except (json.JSONDecodeError, ValueError):
                # Si falla, intentar limpiar
                print(f"Limpiando valor corrupto en key: {key}")
                # Escapar caracteres problemáticos
                clean_value = value.replace("'", "''")
                cur.execute("""
                    UPDATE ir_config_parameter 
                    SET value = %s 
                    WHERE id = %s
                """, (clean_value, id_val))
                fixed_count += 1
    
    print(f"Se limpiaron {fixed_count} registros")
    conn.commit()
    
except Exception as e:
    print(f"Error: {e}")
    conn.rollback()

finally:
    cur.close()
    conn.close()

print("Limpieza completada")
