#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import odoorpc

# Conectar a Odoo
odoo = odoorpc.ODOO('localhost', port=8069)
odoo.login('UPGRADE', 'admin', 'admin')

print("=== FORZANDO ACTUALIZACIÓN DE HELPDESK COMMUNITY ===\n")

# 1. Eliminar vistas antiguas del módulo
print("1. Eliminando vistas antiguas...")
IrView = odoo.env['ir.ui.view']
old_views = IrView.search([('name', 'ilike', 'helpdesk')])
if old_views:
    print(f"   Encontradas {len(old_views)} vistas antiguas. Eliminando...")
    IrView.unlink(old_views)
    print("   ✓ Vistas eliminadas")
else:
    print("   No se encontraron vistas antiguas")

# 2. Eliminar acciones antiguas
print("\n2. Eliminando acciones antiguas...")
IrAction = odoo.env['ir.actions.act_window']
old_actions = IrAction.search([('res_model', '=', 'helpdesk.ticket')])
if old_actions:
    print(f"   Encontradas {len(old_actions)} acciones antiguas. Eliminando...")
    IrAction.unlink(old_actions)
    print("   ✓ Acciones eliminadas")

# 3. Eliminar menús antiguos
print("\n3. Eliminando menús antiguos...")
IrMenu = odoo.env['ir.ui.menu']
old_menus = IrMenu.search([('name', 'ilike', 'helpdesk')])
if old_menus:
    print(f"   Encontrados {len(old_menus)} menús antiguos. Eliminando...")
    IrMenu.unlink(old_menus)
    print("   ✓ Menús eliminados")

# 4. Actualizar el módulo
print("\n4. Actualizando módulo helpdesk_community...")
Module = odoo.env['ir.module.module']
module_id = Module.search([('name', '=', 'helpdesk_community')], limit=1)
if module_id:
    Module.button_immediate_upgrade(module_id)
    print("   ✓ Módulo actualizado correctamente")
else:
    print("   ✗ Módulo no encontrado")

print("\n=== ACTUALIZACIÓN COMPLETADA ===")
print("Por favor, recarga tu navegador con Ctrl+F5")
