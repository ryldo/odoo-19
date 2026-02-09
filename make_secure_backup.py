import zipfile
import os

def zip_folder(folder_path, zip_file):
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            # Calcular nombre relativo para el zip
            arcname = os.path.relpath(file_path, os.path.dirname(folder_path))
            try:
                zip_file.write(file_path, arcname)
            except Exception as e:
                print(f"No se pudo agregar {file}: {e}")

output_filename = "RESPALDO_SEGURO_ODOO.zip"

print(f"Creando {output_filename}...")
with zipfile.ZipFile(output_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
    # Agregar carpeta de modulos
    if os.path.exists("server/custom_addons"):
        print("Agregando Custom Addons...")
        zip_folder("server/custom_addons", zipf)
    
    # Agregar backups
    if os.path.exists("backups"):
        print("Agregando Backups...")
        zip_folder("backups", zipf)
        
    # Agregar scripts raiz
    for file in os.listdir("."):
        if file.endswith(".py") or file.endswith(".bat") or file == ".gitignore":
             zipf.write(file, file)

print("¡Empaquetado completado con exito!")
print("Ahora puedes subir este archivo a GitHub sin bloqueos.")
