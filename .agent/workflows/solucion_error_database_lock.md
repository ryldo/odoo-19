# 🔧 SOLUCIÓN: Error de Database Lock en Odoo

**Fecha:** 2026-01-26  
**Error:** `psycopg2.errors.LockNotAvailable`  
**Base de Datos:** `upgrade`

---

## ❌ ERROR ORIGINAL

```
psycopg2.errors.LockNotAvailable: cancelando la sentencia debido a que 
se agotó el tiempo de espera de candados (locks)
```

**Al intentar:** Instalar el módulo `stock` (Inventario) desde la interfaz web de Odoo

---

## 🔍 DIAGNÓSTICO DEL PROBLEMA

### ¿Qué son los "Database Locks"?

Los **locks (candados)** en PostgreSQL son mecanismos que previenen que múltiples procesos modifiquen la misma tabla simultáneamente.

### ¿Por qué ocurrió este error?

1. **Shells de Python activos:** Teníamos 3 procesos Python conectados a la base de datos `upgrade`:
   - 2 shells interactivos (de configuración anterior)
   - 1 servidor Odoo web
   
2. **Transacción no cerrada:** Los shells mantenían conexiones abiertas con la base de datos

3. **Conflicto de escritura:** Al intentar instalar `stock` desde la web:
   - Odoo intenta crear/modificar columnas en tablas existentes
   - PostgreSQL requiere un "EXCLUSIVE LOCK" para esto
   - Pero las tablas estaban bloqueadas por los shells activos
   - Después de 60 segundos de espera, PostgreSQL cancela la operación

---

## ✅ SOLUCIÓN APLICADA

### Paso 1: Terminar Procesos Activos

```powershell
Get-Process python | Where-Object {$_.Path -like "*Odoo 19.0.20251210*"} | Stop-Process -Force
```

**Resultado:** 
- ✅ Todos los shells Python cerrados
- ✅ Conexiones a la base de datos liberadas
- ✅ Locks eliminados

### Paso 2: Instalar desde Línea de Comandos

```powershell
python odoo-bin -d upgrade -i stock --stop-after-init
```

**Ventajas de este método:**
- No hay interferencia de otras conexiones
- El proceso se ejecuta de forma aislada
- Se cierra automáticamente al terminar (`--stop-after-init`)

### Paso 3: Reiniciar el Servicio

```powershell
Restart-Service -Name "odoo-server-19.0" -Force
```

### Paso 4: Verificación

Estado del módulo:
```
Módulo stock: installed ✅
Almacenes: 1 ✅
```

---

## 📚 MEJORES PRÁCTICAS PARA EVITAR ESTE ERROR

### 1. **Nunca dejar shells Python abiertos**
```python
# Al terminar de usar el shell, siempre:
exit()  # o Ctrl+D
```

### 2. **Instalar módulos desde CLI en producción**
```powershell
# Método seguro:
python odoo-bin -d <database> -i <module> --stop-after-init

# Método inseguro (puede causar locks):
# Desde la interfaz web: Apps → Activar
```

### 3. **Verificar procesos antes de operaciones críticas**
```powershell
# Ver procesos Python activos:
Get-Process python | Where-Object {$_.Path -like "*Odoo*"}

# Matar todos los procesos Odoo:
Get-Process python | Where-Object {$_.Path -like "*Odoo*"} | Stop-Process -Force
```

### 4. **Usar transacciones explícitas en shell**
```python
# Siempre cerrar transacciones:
env.cr.commit()  # Confirmar cambios
# o
env.cr.rollback()  # Deshacer cambios
```

### 5. **Reiniciar PostgreSQL en casos extremos**
```powershell
# Si los locks persisten:
Restart-Service -Name "PostgreSQL_For_Odoo"
```

---

## 🔎 CÓMO DETECTAR LOCKS ACTIVOS

### Desde PostgreSQL (Método Avanzado)

```sql
-- Ver todas las conexiones activas
SELECT 
    pid,
    usename,
    application_name,
    client_addr,
    state,
    query
FROM pg_stat_activity
WHERE datname = 'upgrade';

-- Ver locks activos
SELECT 
    locktype,
    relation::regclass,
    mode,
    granted
FROM pg_locks
WHERE database = (SELECT oid FROM pg_database WHERE datname = 'upgrade');

-- Matar una conexión específica (¡CUIDADO!)
SELECT pg_terminate_backend(<pid>);
```

### Desde Windows (Método Simple)

```powershell
# Ver procesos Odoo
Get-Process python | Format-Table Id, ProcessName, StartTime

# Verificar puertos en uso (Odoo usa 8069)
netstat -ano | findstr "8069"
```

---

## �� ERRORES RELACIONADOS

### Error similar: `DEADLOCK DETECTED`
```
psycopg2.errors.DeadlockDetected: deadlock detected
```

**Causa:** Dos procesos esperando mutuamente por locks.  
**Solución:** Reiniciar PostgreSQL y Odoo.

### Error similar: `RELATION DOES NOT EXIST`
```
psycopg2.errors.UndefinedTable: relation "..." does not exist
```

**Causa:** Instalación interrumpida por lock.  
**Solución:** 
1. Desinstalar el módulo parcialmente instalado
2. Liberar locks
3. Reinstalar desde CLI

### Error similar: `DATABASE IS BEING ACCESSED`
```
database "upgrade" is being accessed by other users
```

**Causa:** Intentar eliminar una BD con conexiones activas.  
**Solución:** Terminar todas las conexiones primero.

---

## 📊 RESUMEN TÉCNICO

| Aspecto | Antes | Después |
|---------|-------|---------|
| **Shells activos** | 3 procesos | 0 procesos |
| **Locks en BD** | Múltiples | Ninguno |
| **Estado módulo stock** | No instalado | ✅ Instalado |
| **Método instalación** | UI Web (bloqueada) | CLI (exitosa) |

---

## 🎯 CONCLUSIÓN

El error de "Lock Not Available" es común cuando se trabaja con shells interactivos en Odoo. La solución es simple:

1. **Cerrar todos los shells** antes de instalar módulos
2. **Usar CLI** para operaciones críticas
3. **Reiniciar servicios** para limpiar estado

**Estado actual:**
- ✅ Módulo de Inventario instalado
- ✅ Base de datos `upgrade` operativa
- ✅ Almacén configurado y listo

---

**Última Actualización:** 2026-01-26 13:11  
**Estado de la Base de Datos:** ✅ Saludable
