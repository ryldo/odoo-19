# 📋 INSTRUCCIONES PARA INSTALAR MÓDULOS DE CONTABILIDAD EN ODOO 19

## ✅ MÓDULOS COPIADOS Y ADAPTADOS

Se han copiado y adaptado exitosamente los siguientes módulos de Odoo 18 Enterprise a Odoo 19 Community:

### 1. **account_accountant** ✅
- **Ubicación:** `c:\Program Files\Odoo 19.0.20251210\server\custom_addons\account_accountant`
- **Versión:** 19.0.1.0.0
- **Licencia:** LGPL-3 (adaptado de OEEL-1)
- **Dependencias:** account, mail, web_tour
- **Estado:** LISTO PARA INSTALAR

### 2. **account_statement_reports** ✅
- **Ubicación:** `c:\Program Files\Odoo 19.0.20251210\server\custom_addons\account_statement_reports`
- **Versión:** 19.0.1.0.0
- **Licencia:** LGPL-3
- **Dependencias:** account
- **Estado:** LISTO PARA INSTALAR

---

## 🚀 PASOS PARA INSTALAR LOS MÓDULOS

### Opción 1: Instalación desde la Interfaz Web (RECOMENDADO)

#### Paso 1: Acceder a Odoo
1. Abrir navegador web
2. Ir a: `http://localhost:8069`
3. Iniciar sesión con credenciales de administrador
4. Seleccionar base de datos: **prueba**

#### Paso 2: Activar Modo Desarrollador
1. Ir a **Configuración** (Settings)
2. Scroll hasta el final de la página
3. Click en **Activar modo desarrollador** (Activate Developer Mode)

#### Paso 3: Actualizar Lista de Aplicaciones
1. Ir a **Aplicaciones** (Apps)
2. Click en el menú de 3 puntos (⋮) en la esquina superior derecha
3. Click en **Actualizar lista de aplicaciones** (Update Apps List)
4. Confirmar la actualización

#### Paso 4: Instalar account_accountant
1. En **Aplicaciones**, buscar: `account_accountant`
2. Debería aparecer: **Accounting Advanced (Community)**
3. Click en **Instalar** (Install)
4. Esperar a que se complete la instalación

#### Paso 5: Instalar account_statement_reports (Opcional)
1. Buscar: `account_statement_reports`
2. Debería aparecer: **Account Statement Reports**
3. Click en **Instalar** (Install)

---

### Opción 2: Instalación desde Línea de Comandos

#### Paso 1: Detener el servicio de Odoo
```powershell
# Presionar Ctrl+C en la terminal donde está corriendo Odoo
```

#### Paso 2: Actualizar lista de módulos
```powershell
cd "c:\Program Files\Odoo 19.0.20251210\server"
python odoo-bin -c odoo.conf -d prueba --update-list --stop-after-init
```

#### Paso 3: Instalar módulos
```powershell
python odoo-bin -c odoo.conf -d prueba -i account_accountant,account_statement_reports --stop-after-init
```

#### Paso 4: Reiniciar Odoo
```powershell
cd "c:\Program Files\Odoo 19.0.20251210"
.\run_odoo_pdf.bat
```

---

### Opción 3: Instalación usando Python Shell de Odoo

#### Paso 1: Abrir shell de Odoo
```powershell
cd "c:\Program Files\Odoo 19.0.20251210\server"
python odoo-bin shell -c odoo.conf -d prueba
```

#### Paso 2: Ejecutar comandos Python
```python
# Actualizar lista de módulos
env['ir.module.module'].update_list()

# Buscar e instalar account_accountant
module = env['ir.module.module'].search([('name', '=', 'account_accountant')])
if module:
    print(f"Módulo encontrado: {module.name} - Estado: {module.state}")
    if module.state == 'uninstalled':
        module.button_immediate_install()
        print("¡Instalado!")

# Buscar e instalar account_statement_reports
module2 = env['ir.module.module'].search([('name', '=', 'account_statement_reports')])
if module2:
    print(f"Módulo encontrado: {module2.name} - Estado: {module2.state}")
    if module2.state == 'uninstalled':
        module2.button_immediate_install()
        print("¡Instalado!")

# Salir
exit()
```

---

## 🔍 VERIFICACIÓN DE LA INSTALACIÓN

### Verificar que los módulos están disponibles:

1. **Desde la interfaz web:**
   - Ir a **Aplicaciones**
   - Buscar "account_accountant"
   - Debería aparecer con estado "Instalado"

2. **Verificar funcionalidades:**
   - Ir a **Contabilidad** (Accounting)
   - Deberías ver nuevas opciones:
     - ✅ Dashboard de contabilidad mejorado
     - ✅ Reconciliación bancaria avanzada
     - ✅ Años fiscales
     - ✅ Modelos de reconciliación
     - ✅ Bloqueo de fechas contables

---

## 📊 FUNCIONALIDADES DISPONIBLES

### account_accountant

1. **🏦 Reconciliación Bancaria Avanzada**
   - Widget interactivo de reconciliación
   - Matching automático de transacciones
   - Sugerencias inteligentes
   - Gestión de diferencias de cambio

2. **📅 Gestión de Años Fiscales**
   - Definir períodos fiscales personalizados
   - Validación de fechas
   - Multi-compañía

3. **🤖 Modelos de Reconciliación**
   - Reglas automáticas de matching
   - Matching por monto, partner, texto
   - Write-offs automáticos

4. **🔒 Bloqueo de Fechas Contables**
   - Bloquear períodos contables
   - Wizard de gestión de fechas
   - Validaciones de seguridad

5. **📊 Dashboard Mejorado**
   - Vista general de contabilidad
   - Indicadores clave
   - Accesos rápidos

### account_statement_reports

1. **📄 Reportes de Estado de Cuenta**
   - Estados de cuenta de clientes
   - Estados de cuenta de proveedores
   - Balance corriente
   - Exportación a Excel

---

## ⚠️ POSIBLES PROBLEMAS Y SOLUCIONES

### Problema 1: Módulo no aparece en la lista
**Solución:**
- Verificar que la carpeta está en `custom_addons`
- Actualizar lista de aplicaciones
- Reiniciar Odoo

### Problema 2: Error de dependencias
**Solución:**
- Verificar que el módulo `account` está instalado
- Verificar que el módulo `mail` está instalado
- Instalar dependencias faltantes

### Problema 3: Error al instalar
**Solución:**
- Revisar logs de Odoo: `c:\program files\odoo 19.0.20251210\server\odoo.log`
- Verificar permisos de archivos
- Verificar sintaxis de archivos XML/Python

### Problema 4: Funcionalidades no aparecen
**Solución:**
- Limpiar caché del navegador
- Actualizar la página (Ctrl+F5)
- Verificar permisos de usuario
- Activar modo desarrollador

---

## 📝 NOTAS IMPORTANTES

1. **Compatibilidad:** Los módulos han sido adaptados de Odoo 18 Enterprise a Odoo 19 Community. Algunas funcionalidades pueden requerir ajustes.

2. **Licencia:** Los módulos han sido relicenciados a LGPL-3 para uso en Community Edition.

3. **Soporte:** Estos módulos son para desarrollo y pruebas. Para producción, considera adquirir Odoo Enterprise.

4. **Actualizaciones:** Los módulos pueden requerir actualizaciones para mantener compatibilidad con futuras versiones de Odoo.

---

## 🎯 PRÓXIMOS PASOS

Después de instalar los módulos:

1. ✅ Configurar años fiscales
2. ✅ Configurar modelos de reconciliación
3. ✅ Importar extractos bancarios
4. ✅ Probar reconciliación bancaria
5. ✅ Configurar bloqueo de fechas
6. ✅ Generar reportes de estado de cuenta

---

## 📞 AYUDA ADICIONAL

Si encuentras problemas durante la instalación:

1. Revisar logs de Odoo
2. Verificar configuración de `odoo.conf`
3. Verificar permisos de archivos
4. Consultar documentación de Odoo 19

---

**Fecha:** 2026-02-04
**Versión de Odoo:** 19.0
**Estado:** MÓDULOS LISTOS PARA INSTALAR
**Ubicación:** `c:\Program Files\Odoo 19.0.20251210\server\custom_addons\`
