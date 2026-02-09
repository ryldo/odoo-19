---
description: Configuración del Certificado Digital SUNAT en Odoo 19
---

# 🔐 Configuración del Certificado Digital SUNAT
## Base de Datos: upgrade

---

## PASO 1: Acceso al Módulo de Certificados

### 1.1 Acceso a Odoo
```
URL: http://localhost:8069
Base de Datos: upgrade
Usuario: admin
Contraseña: admin
```

### 1.2 Navegación
1. Ir a **Facturación** (Invoicing/Accounting)
2. Ir a **Configuración** (Configuration)
3. Buscar **Certificados SUNAT**

**NOTA:** Si no aparece el menú, verificar que el módulo `l10n_pe_sunat` esté instalado.

---

## PASO 2: Crear Registro de Certificado

### 2.1 Datos del Formulario

Haz clic en **"Crear"** y completa:

| Campo | Valor | Ejemplo |
|-------|-------|---------|
| **Nombre** | Nombre descriptivo | "Certificado 2026 - Empresa Prueba" |
| **Archivo (.pfx / .p12)** | Subir archivo | `mi_certificado.pfx` |
| **Contraseña del Certificado** | Clave del .pfx | `MiClave123` |
| **Fecha Inicio** | Fecha de emisión | 2025-01-01 |
| **Fecha Expiración** | Fecha de vencimiento | 2026-12-31 |
| **Activo** | Marcar como activo | ✅ |

### 2.2 Validación
El sistema validará automáticamente:
- Que el archivo sea un certificado válido (.pfx/.p12)
- Que la contraseña sea correcta
- Que no esté expirado

---

## PASO 3: Vincular Certificado a la Compañía

### 3.1 Acceso a Configuración de Compañía
1. Ir a **Ajustes** (Settings)
2. Ir a **Usuarios & Compañías → Compañías**
3. Abrir **Empresa de Prueba S.A.C.**

### 3.2 Pestaña "Facturación Electrónica SUNAT"

Completar los siguientes campos:

| Campo | Descripción | Ejemplo Producción | Ejemplo Homologación |
|-------|-------------|-------------------|---------------------|
| **Certificado Digital** | Seleccionar el certificado creado | Certificado 2026 | Certificado Prueba |
| **URL del OSE/SUNAT** | Endpoint para envío de XML | `https://e-factura.sunat.gob.pe/ol-ti-itcpfegem/billService` | `https://e-beta.sunat.gob.pe/ol-ti-itcpfegem-beta/billService` |
| **Usuario SOL** | RUC + Usuario SUNAT | `20123456789MODDATOS` | `20123456789MODDATOS` |
| **Clave SOL** | Contraseña SOL | `tu_clave_SOL` | `MODDATOS` |

### 3.3 URLs Importantes de SUNAT

**Producción (Facturas Reales):**
```
https://e-factura.sunat.gob.pe/ol-ti-itcpfegem/billService
```

**Homologación (Pruebas):**
```
https://e-beta.sunat.gob.pe/ol-ti-itcpfegem-beta/billService
```

**Credenciales de Homologación (Públicas):**
- Usuario: `20123456789MODDATOS`
- Clave: `MODDATOS`

---

## PASO 4: Verificación de la Configuración

### 4.1 Crear una Factura de Prueba

1. Ir a **Facturación → Clientes → Facturas**
2. Crear una nueva factura:
   - Cliente: Cualquier contacto con RUC válido
   - Producto: Un servicio o producto de prueba
   - Confirmar la factura

### 4.2 Validar Generación de XML

Después de confirmar la factura, verificar en la pestaña **"Otra Información"**:

✅ Campos que deben aparecer:
- **Hash XML**: Hash SHA-1 del documento firmado
- **Contenido QR**: Cadena de texto para el código QR
- **Tipo de Operación SUNAT**: Seleccionado correctamente

### 4.3 Revisar el PDF

Imprimir la factura y verificar:
- ✅ Código QR visible en la esquina superior derecha
- ✅ Hash del documento al pie de página
- ✅ Leyenda legal de facturación electrónica

---

## PASO 5: Envío a SUNAT (No automático por ahora)

**NOTA IMPORTANTE:** 
Nuestro módulo actual (`l10n_pe_sunat`) genera:
- ✅ El XML UBL 2.1 base
- ✅ La firma digital (estructura básica)
- ✅ El código QR
- ✅ El hash

**Pendiente de desarrollo completo:**
- ❌ Envío automático a SUNAT/OSE
- ❌ Lectura de la respuesta CDR (Constancia de Recepción)
- ❌ Manejo de rechazos y observaciones

Para envío manual:
1. Exportar el XML generado
2. Subirlo al portal SUNAT o usar un PSE (Proveedor de Servicios Electrónicos)
3. Registrar manualmente el CDR en Odoo

---

## TROUBLESHOOTING: Problemas Comunes

### Error: "El certificado no es válido"
- **Causa:** Archivo corrupto, contraseña incorrecta o formato no soportado
- **Solución:** Verificar que sea un archivo `.pfx` o `.p12` y que la clave sea correcta

### Error: "Certificado expirado"
- **Causa:** La fecha de hoy está fuera del rango de validez
- **Solución:** Renovar el certificado con la entidad certificadora

### No aparece el menú "Certificados SUNAT"
- **Causa:** Módulo `l10n_pe_sunat` no está instalado
- **Solución:** Ir a Apps → Buscar "l10n_pe_sunat" → Activar

### Hash o QR no se genera
- **Causa:** Certificado no vinculado a la compañía
- **Solución:** Verificar en Configuración de Compañía que el certificado esté seleccionado

---

## SIGUIENTES PASOS DESPUÉS DEL CERTIFICADO

Una vez configurado el certificado digital, puedes avanzar con:

### 1. **Módulo de Ventas (Sales)**
   - Configurar listas de precios
   - Crear órdenes de venta
   - Flujo completo: Cotización → Orden → Factura → Cobro

### 2. **Módulo de Inventario (Inventory/Stock)**
   - Configurar almacenes
   - Reglas de reabastecimiento
   - Operaciones de picking y packing
   - Integración con Compras y Ventas

### 3. **Módulo de CRM**
   - Gestión de oportunidades
   - Pipeline de ventas
   - Seguimiento de clientes potenciales

### 4. **Módulo de Combustibles** (Personalizado)
   - Ya tienes el módulo `combustible1` en el sistema
   - Requiere configuración de vehículos, choferes y despachos

### 5. **Reportes SUNAT**
   - PLE (Programa de Libros Electrónicos)
   - SIRE (Sistema Integrado de Registros Electrónicos)
   - Registro de Compras y Ventas

---

**Última Actualización:** 2026-01-26 11:41
**Estado:** Pendiente de configuración ⚠️
