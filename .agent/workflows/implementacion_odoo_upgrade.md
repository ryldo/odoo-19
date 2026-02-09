---
description: Guía de Implementación Profesional - Base de Datos UPGRADE
---

# Implementación Profesional de Odoo 19 - Localización Perú
## Base de Datos: `upgrade`

Esta guía documenta el proceso de implementación paso a paso siguiendo las mejores prácticas de PETI Soluciones Productivas.

---

## ✅ FASE 1: CIMIENTOS - COMPLETADO

### 1.1 Creación de Base de Datos
- ✅ Base de datos `upgrade` creada sin datos demo
- ✅ Módulo `base` inicializado

### 1.2 Módulos Instalados
- ✅ `l10n_pe` - Localización Peruana (Plan Contable PCGE)
- ✅ `account` - Contabilidad/Facturación
- ✅ `account_edi` - Facturación Electrónica
- ✅ `purchase` - Gestión de Compras
- ✅ `l10n_pe_sunat` - Certificación SUNAT Avanzada (Personalizado)

### 1.3 Configuración de Compañía
```python
Nombre: Empresa de Prueba S.A.C.
RUC: 20123456789
País: Perú
Dirección: Av. Larco 123, Lima
Distrito: Miraflores (Ubigeo configurado)
```

### 1.4 Impuestos Base
- ✅ IGV 18% (Ventas) - Código SUNAT: 1000
- ✅ IGV 18% (Compras) - Creado automáticamente por hook

### 1.5 Diarios Contables
- ✅ Diario de Ventas - Configurado para usar Documentos Latam
- ✅ Códigos de Series: F001 (Facturas), B001 (Boletas)

---

## 🚧 FASE 2: DATOS MAESTROS - EN PROCESO

### 2.1 Contactos (Partners)
**Objetivo:** Configurar clientes y proveedores con validación de RUC/DNI

#### Pasos Necesarios:
1. Crear categorías de contactos (Cliente, Proveedor, Ambos)
2. Configurar tipos de identificación (Catálogo 06 SUNAT):
   - DNI (01)
   - RUC (06)
   - Carné de Extranjería (04)
   - Pasaporte (07)
3. Importar/Crear contactos de prueba con datos válidos

#### Validaciones Importantes:
- RUC debe tener 11 dígitos
- DNI debe tener 8 dígitos
- Dirección debe incluir Ubigeo (Distrito)

---

### 2.2 Productos y Servicios
**Objetivo:** Crear catálogo de productos con impuestos correctos

#### Pasos Necesarios:
1. Crear categorías de productos:
   - Productos Almacenables (con control de stock)
   - Servicios (sin stock)
   - Gastos (para compras internas)

2. Configurar plantilla de producto base:
   ```
   Impuesto de Venta: IGV 18%
   Impuesto de Compra: IGV 18% (Compras)
   Método de Costeo: FIFO o Promedio
   ```

3. Configurar Unidades de Medida (UoM) según SUNAT:
   - NIU (Unidad)
   - ZZ (Servicio)
   - KGM (Kilogramo)
   - etc.

---

## ⏭️ FASE 3: CICLO DE COMPRAS (Próximo)

### 3.1 Configuración de Compras
- [ ] Crear Orden de Compra de Prueba
- [ ] Recepción de Mercancía y validación de stock
- [ ] Registro de Factura de Proveedor con tipo de documento SUNAT

### 3.2 Validaciones:
- Tipo de Documento del Proveedor (Factura 01, Boleta 03)
- Número de Comprobante
- Aplicación correcta del IGV de compras

---

## ⏭️ FASE 4: CICLO DE VENTAS Y FACTURACIÓN ELECTRÓNICA

### 4.1 Configuración de Certificado Digital
**Pendiente:** Cargar archivo `.pfx` en:
- Configuración → Certificados SUNAT
- Vincular certificado a la compañía
- Configurar credenciales SOL (Usuario y Clave)

### 4.2 Emisión de Facturas Electrónicas
- [ ] Crear Orden de Venta
- [ ] Generar Factura con serie F001
- [ ] Firmar XML con certificado
- [ ] Generar código QR
- [ ] Envío a SUNAT/OSE

---

## 🎯 ACCIONES INMEDIATAS

### Para el Usuario:
1. **Acceder a Odoo:**
   ```
   URL: http://localhost:8069
   Base de Datos: upgrade
   Usuario: admin
   Contraseña: admin
   ```

2. **Verificar Configuración:**
   - Ir a **Ajustes → Usuarios y Compañías → Compañías**
   - Verificar que el RUC y Ubigeo estén correctos
   - Ir a **Facturación → Configuración → Diarios**
   - Verificar que "Facturas Electrónicas" tenga "Usar Documentos" activado

3. **Próximo Paso Manual:**
   - Crear al menos 2 contactos de prueba (1 cliente, 1 proveedor)
   - Crear al menos 5 productos/servicios de prueba

---

## 📚 Recursos de Referencia

- Video PETI: Configuración Básica y Datos Maestros
- Catálogos SUNAT: https://www.mifacturacion.pe/catalogos-sunat-facturacion-electronica/
- Documentación Odoo PE: https://www.odoo.com/documentation/17.0/applications/finance/fiscal_localizations/peru.html

---

## 🐛 Errores Resueltos

1. **Model 'purchase.order' does not exist**
   - Solución: Agregada dependencia `purchase` al manifiesto de `l10n_pe_sunat`

2. **View tag 'tree' is invalid**
   - Solución: Migradas vistas de `<tree>` a `<list>` para Odoo 19

3. **Cannot convert res.company.country_id to SQL**
   - Solución: Cambiado búsqueda de compañía en `hooks.py` a usar `.filtered()`

---

**Última Actualización:** 2026-01-26 11:05
**Estado:** Fase 1 Completada ✅ | Fase 2 En Proceso 🚧
