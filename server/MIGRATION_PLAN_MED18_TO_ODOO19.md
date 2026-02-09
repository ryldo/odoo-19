# Plan de Migración de Odoo 18 a Odoo 19 - Base de Datos med18

## Fecha: 2026-02-03

## 📋 Archivos Identificados

### Base de Datos Odoo 18
- **Ubicación**: `C:\Users\USUARIO\Documents\meditech\med18\root\odoo\med18`
- **Backup SQL**: `backup_odoo.sql` (3.8 GB)
- **Addons Enterprise**: `addons/` (incluye account_accountant y otros módulos Enterprise)

### Odoo 19 Destino
- **Ubicación**: `C:\Program Files\Odoo 19.0.20251210`
- **Base de datos actual**: `upgrade`

## 🎯 Objetivos de la Migración

1. Restaurar la base de datos med18 en PostgreSQL
2. Copiar los módulos Enterprise de Odoo 18 a Odoo 19
3. Actualizar la base de datos a Odoo 19
4. Migrar los módulos de contabilidad completos
5. Integrar los módulos peruanos ya instalados

## 📝 Pasos de Migración

### Paso 1: Preparación
- [ ] Detener el servidor Odoo 19
- [ ] Crear backup de la base de datos actual `upgrade`
- [ ] Verificar espacio en disco

### Paso 2: Restaurar Base de Datos med18
- [ ] Crear nueva base de datos `med18_migrated` en PostgreSQL
- [ ] Restaurar `backup_odoo.sql` en la nueva base de datos
- [ ] Verificar integridad de la restauración

### Paso 3: Copiar Módulos Enterprise
- [ ] Identificar módulos Enterprise en med18/addons
- [ ] Copiar módulos a Odoo 19 (enterprise addons path)
- [ ] Verificar compatibilidad de módulos

### Paso 4: Actualización a Odoo 19
- [ ] Configurar odoo.conf para usar la nueva base de datos
- [ ] Ejecutar actualización de base de datos con `-u all`
- [ ] Resolver errores de migración
- [ ] Verificar módulos instalados

### Paso 5: Integración de Módulos Peruanos
- [ ] Verificar compatibilidad de módulos l10n_pe_edi
- [ ] Actualizar módulos peruanos si es necesario
- [ ] Probar funcionalidad de facturación electrónica

### Paso 6: Verificación Final
- [ ] Probar acceso al tablero contable
- [ ] Verificar informes financieros
- [ ] Probar creación de facturas
- [ ] Verificar datos migrados

## ⚠️ Consideraciones Importantes

### Módulos Enterprise Identificados en med18
- account_accountant
- account_statement_reports
- Y otros módulos Enterprise

### Posibles Problemas
1. **Incompatibilidad de versiones**: Algunos módulos de Odoo 18 pueden no ser compatibles con Odoo 19
2. **Cambios en la API**: Odoo 19 tiene cambios significativos en modelos y vistas
3. **Dependencias**: Algunos módulos pueden requerir actualizaciones

### Soluciones Preparadas
- Usar modo de actualización con `--log-level=debug`
- Deshabilitar módulos problemáticos temporalmente
- Actualizar código de módulos incompatibles

## 🔧 Comandos a Ejecutar

### 1. Crear nueva base de datos
```powershell
$env:PGPASSWORD='openpgpwd'
& "c:\program files\odoo 19.0.20251210\postgresql\bin\createdb.exe" -h localhost -U openpg med18_migrated
```

### 2. Restaurar backup
```powershell
$env:PGPASSWORD='openpgpwd'
& "c:\program files\odoo 19.0.20251210\postgresql\bin\psql.exe" -h localhost -U openpg -d med18_migrated -f "C:\Users\USUARIO\Documents\meditech\med18\root\odoo\med18\backup_odoo.sql"
```

### 3. Copiar módulos Enterprise
```powershell
Copy-Item -Path "C:\Users\USUARIO\Documents\meditech\med18\root\odoo\med18\addons\account_accountant" -Destination "C:\Program Files\Odoo 19.0.20251210\server\custom_addons\" -Recurse
```

### 4. Actualizar base de datos
```powershell
& "C:\Program Files\Odoo 19.0.20251210\python\python.exe" "C:\Program Files\Odoo 19.0.20251210\server\odoo-bin" -c "C:\Program Files\Odoo 19.0.20251210\server\odoo.conf" -d med18_migrated -u all --stop-after-init
```

## 📊 Estimación de Tiempo

- Restauración de base de datos: 15-30 minutos
- Copia de módulos: 5-10 minutos
- Actualización de base de datos: 30-60 minutos
- Resolución de errores: Variable (30-120 minutos)
- **Total estimado**: 2-4 horas

## ✅ Criterios de Éxito

- [ ] Base de datos restaurada sin errores
- [ ] Todos los módulos Enterprise funcionando
- [ ] Tablero contable completo visible
- [ ] Informes financieros accesibles
- [ ] Módulos peruanos de facturación electrónica funcionando
- [ ] Datos de clientes, productos y facturas intactos
