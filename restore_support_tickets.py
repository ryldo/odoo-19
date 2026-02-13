import zipfile
import os
import shutil

zip_file = "RESPALDO_SEGURO_ODOO.zip"
extract_path = "server/custom_addons"
target_module = "support_tickets"

print(f"Restaurando '{target_module}' desde {zip_file}...")

try:
    with zipfile.ZipFile(zip_file, 'r') as zip_ref:
        # Filtrar solo los archivos de support_tickets
        members = [m for m in zip_ref.namelist() if f"custom_addons/{target_module}/" in m]
        
        if not members:
            print(f"Error: No se encontro el modulo '{target_module}' en el respaldo.")
        else:
            # Extraer
            for member in members:
                # El zip tiene la ruta 'server/custom_addons/support_tickets/...'
                # Queremos extraerlo en el directorio actual para que caiga en su sitio
                zip_ref.extract(member, ".")
            
            print(f"¡Modulo '{target_module}' restaurado exitosamente en '{extract_path}/{target_module}'!")

except Exception as e:
    print(f"Error al restaurar: {e}")
