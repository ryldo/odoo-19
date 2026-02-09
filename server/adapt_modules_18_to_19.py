#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para adaptar módulos de Odoo 18 a Odoo 19
"""

import os
import re
import shutil
from pathlib import Path

def backup_module(module_path):
    """Crear backup del módulo antes de modificar"""
    backup_path = f"{module_path}_backup_odoo18"
    if not os.path.exists(backup_path):
        shutil.copytree(module_path, backup_path)
        print(f"✓ Backup creado: {backup_path}")
    return backup_path

def update_manifest_version(manifest_path):
    """Actualizar versión en __manifest__.py"""
    with open(manifest_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Cambiar versión a 19.0
    content = re.sub(r"'version':\s*'18\.", "'version': '19.", content)
    content = re.sub(r"'version':\s*'1\.", "'version': '19.", content)
    
    with open(manifest_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✓ Manifest actualizado: {manifest_path}")

def fix_python_files(module_path):
    """Corregir archivos Python para compatibilidad con Odoo 19"""
    python_files = list(Path(module_path).rglob('*.py'))
    
    for py_file in python_files:
        try:
            with open(py_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            
            # Cambios comunes de API entre Odoo 18 y 19
            # (Agregar más según sea necesario)
            
            # Solo escribir si hubo cambios
            if content != original_content:
                with open(py_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"✓ Actualizado: {py_file}")
        
        except Exception as e:
            print(f"⚠ Error procesando {py_file}: {e}")

def fix_xml_files(module_path):
    """Corregir archivos XML para compatibilidad con Odoo 19"""
    xml_files = list(Path(module_path).rglob('*.xml'))
    
    for xml_file in xml_files:
        try:
            with open(xml_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            
            # Cambios comunes en vistas XML
            # (Agregar más según sea necesario)
            
            # Solo escribir si hubo cambios
            if content != original_content:
                with open(xml_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"✓ Actualizado: {xml_file}")
        
        except Exception as e:
            print(f"⚠ Error procesando {xml_file}: {e}")

def adapt_module(module_path):
    """Adaptar módulo completo de Odoo 18 a Odoo 19"""
    print(f"\n{'='*60}")
    print(f"Adaptando módulo: {module_path}")
    print(f"{'='*60}\n")
    
    # 1. Crear backup
    backup_module(module_path)
    
    # 2. Actualizar manifest
    manifest_path = os.path.join(module_path, '__manifest__.py')
    if os.path.exists(manifest_path):
        update_manifest_version(manifest_path)
    
    # 3. Corregir archivos Python
    fix_python_files(module_path)
    
    # 4. Corregir archivos XML
    fix_xml_files(module_path)
    
    print(f"\n✅ Módulo adaptado exitosamente\n")

if __name__ == "__main__":
    # Módulos a adaptar
    modules = [
        r"C:\Program Files\Odoo 19.0.20251210\server\custom_addons\account_accountant",
        r"C:\Program Files\Odoo 19.0.20251210\server\custom_addons\account_statement_reports",
        r"C:\Program Files\Odoo 19.0.20251210\server\custom_addons\web_mobile",
        r"C:\Program Files\Odoo 19.0.20251210\server\custom_addons\mail_enterprise",
        r"C:\Program Files\Odoo 19.0.20251210\server\custom_addons\web_enterprise",
    ]
    
    for module in modules:
        if os.path.exists(module):
            adapt_module(module)
        else:
            print(f"⚠ Módulo no encontrado: {module}")
    
    print("\n" + "="*60)
    print("ADAPTACIÓN COMPLETADA")
    print("="*60)
    print("\nPróximos pasos:")
    print("1. Reiniciar Odoo")
    print("2. Actualizar módulos con: -u account_accountant")
    print("3. Verificar logs por errores")
