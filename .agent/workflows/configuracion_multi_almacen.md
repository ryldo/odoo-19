# 📦 CONFIGURACIÓN MULTI-ALMACÉN: ALMACÉN CENTRAL + 3 TIENDAS

**Base de Datos:** `upgrade`  
**Fecha:** 2026-01-26  
**Estructura:** 1 Almacén Central + 3 Tiendas (Quiñones, Rivero, Cuzco)

---

## 🏢 ESTRUCTURA IMPLEMENTADA

```
┌─────────────────────────────────┐
│   ALMACÉN CENTRAL LIMA          │
│   Código: WH-CENTRAL            │
│   Stock: 100 unidades/producto  │
└──────────────┬──────────────────┘
               │
       ┌───────┴────────┬─────────────┐
       │                │             │
┌──────▼──────┐  ┌──────▼──────┐  ┌──▼──────────┐
│  TIENDA     │  │  TIENDA     │  │  TIENDA     │
│  QUIÑONES   │  │  RIVERO     │  │  CUZCO      │
│  WH-QUIN    │  │  WH-RIV     │  │  WH-CUZ     │
│  20 unid.   │  │  20 unid.   │  │  20 unid.   │
└─────────────┘  └─────────────┘  └─────────────┘
```

---

## ✅ ALMACENES CONFIGURADOS

### 1. **Almacén Central Lima** (`WH-CENTRAL`)
- **Función:** Centro de distribución principal
- **Ubicación Stock:** `WH-CENTRAL/Existencias`
- **Ubicación Entrada:** `WH-CENTRAL/Entrada`
- **Ubicación Salida:** `WH-CENTRAL/Salida`
- **Stock Inicial:** 100 unidades por producto
- **Uso:** Recibe mercancía de proveedores y distribuye a tiendas

### 2. **Tienda Quiñones** (`WH-QUIN`)
- **Función:** Punto de venta retail
- **Ubicación Stock:** `WH-QUIN/Existencias`
- **Stock Inicial:** 20 unidades por producto
- **Uso:** Ventas directas a clientes finales

### 3. **Tienda Rivero** (`WH-RIV`)
- **Función:** Punto de venta retail
- **Ubicación Stock:** `WH-RIV/Existencias`
- **Stock Inicial:** 20 unidades por producto
- **Uso:** Ventas directas a clientes finales

### 4. **Tienda Cuzco** (`WH-CUZ`)
- **Función:** Punto de venta retail
- **Ubicación Stock:** `WH-CUZ/Existencias`
- **Stock Inicial:** 20 unidades por producto
- **Uso:** Ventas directas a clientes finales

---

## 🔄 FLUJOS DE TRABAJO OPERATIVOS

### FLUJO 1: Recepción de Compras (Proveedor → Central)

```
1. Crear Orden de Compra
   - Producto: Laptop HP Pavilion 15
   - Cantidad: 50 unidades
   - Almacén: WH-CENTRAL

2. Confirmar Orden de Compra
   - Se genera automáticamente una recepción

3. Validar Recepción
   - Ubicación destino: WH-CENTRAL/Existencias
   - Stock se actualiza automáticamente
```

**Ruta en Odoo:**
```
Compras → Órdenes de Compra → Crear
→ Confirmar → Recibir Productos
```

---

### FLUJO 2: Transferencia Central → Tienda (Reabastecimiento)

```
1. Crear Transferencia Interna
   - Origen: Almacén Central Lima (WH-CENTRAL)
   - Destino: Tienda Quiñones (WH-QUIN)
   - Producto: Mouse Inalámbrico Logitech
   - Cantidad: 10 unidades

2. Confirmar Transferencia
   - Estado: Listo para procesar

3. Validar Transferencia
   - Stock se descuenta de WH-CENTRAL
   - Stock se suma en WH-QUIN
```

**Ruta en Odoo:**
```
Inventario → Operaciones → Transferencias
→ Crear → Seleccionar almacenes → Confirmar → Validar
```

---

### FLUJO 3: Venta directa desde Tienda

```
1. Crear Orden de Venta
   - Cliente: Comercial Los Andes S.A.C.
   - Producto: Laptop HP Pavilion 15 (x2)
   - Almacén: Tienda Rivero (WH-RIV)

2. Confirmar Orden de Venta
   - Se genera automáticamente una entrega desde WH-RIV

3. Validar Entrega
   - Stock se descuenta de WH-RIV/Existencias

4. Crear Factura
   - Tipo: Factura (F001)
   - IGV 18% aplicado automáticamente
```

**Ruta en Odoo:**
```
Ventas → Órdenes → Crear
→ Seleccionar almacén WH-RIV
→ Confirmar → Validar Entrega → Crear Factura
```

---

### FLUJO 4: Consulta de Stock por Almacén

```
1. Ir a Inventario → Reportes → Valoración de Inventario

2. Filtrar por Almacén
   - Seleccionar: WH-QUIN (Tienda Quiñones)

3. Ver stock actual
   - Laptop HP Pavilion 15: 20 unidades
   - Mouse Inalámbrico: 20 unidades
   - Teclado Mecánico: 20 unidades
```

**Ruta alternativa:**
```
Inventario → Productos → Productos
→ Seleccionar producto → Ver botón "A mano"
→ Ver cantidades por ubicación
```

---

## 📊 VENTAJAS DE ESTA CONFIGURACIÓN

### ✅ Control Total
- **Inventario separado:** Cada tienda tiene su propio stock
- **Trazabilidad:** Puedes ver exactamente dónde está cada producto
- **Auditoría:** Historial completo de transferencias

### ✅ Reportes Precisos
- **Stock por tienda:** Reportes individuales por almacén
- **Valoración separada:** Costo de inventario por ubicación
- **Rotación de productos:** Análisis de ventas por tienda

### ✅ Facturación Correcta
- **Facturas por tienda:** Cada tienda puede emitir desde su stock
- **Series independientes:** Puedes configurar series F001, F002, etc. por tienda
- **Comisiones:** Puedes calcular comisiones por vendedor/tienda

---

## ⚙️ CONFIGURACIONES AVANZADAS DISPONIBLES

### 1. Reglas de Reabastecimiento Automático

**Función:** Crear automáticamente transferencias cuando el stock baja de un mínimo

```python
# Configurar para Tienda Quiñones
Producto: Laptop HP Pavilion 15
Stock Mínimo: 5 unidades
Stock Máximo: 20 unidades
Almacén Origen: WH-CENTRAL
Almacén Destino: WH-QUIN
```

**Resultado:**
- Cuando WH-QUIN tenga menos de 5 laptops
- Odoo crea automáticamente una transferencia de 15 unidades desde Central

**Ruta:**
```
Inventario → Configuración → Reglas de Reabastecimiento → Crear
```

---

### 2. Rutas de Fabricación/Dropshipping

**Función:** Enviar productos directamente del proveedor a la tienda (sin pasar por central)

```
Proveedor → Tienda Cuzco (saltando el Central)
```

**Configuración:**
```
Compras → Crear Orden
→ Entregar a: WH-CUZ (Tienda Cuzco)
```

---

### 3. Transferencias entre Tiendas

**Función:** Mover stock entre tiendas hermanas

```
Tienda Quiñones → Tienda Rivero
```

**Configuración:**
```
Inventario → Transferencias → Crear
→ Origen: WH-QUIN
→ Destino: WH-RIV
```

---

## 🎯 CASOS DE USO REALES

### Caso 1: Promoción en Tienda Quiñones
**Escenario:** Promoción de laptops, se vende más de lo previsto

```
1. Ver stock actual en WH-QUIN: 5 laptops
2. Crear transferencia urgente:
   - Origen: WH-CENTRAL (100 disponibles)
   - Destino: WH-QUIN
   - Cantidad: 20 laptops
3. Validar transferencia
4. Continuar vendiendo sin detener la operación
```

---

### Caso 2: Centralización de Inventario Lento
**Escenario:** Teclados mecánicos no se venden bien en Cuzco

```
1. Ver stock en WH-CUZ: 18 teclados (de 20 originales)
2. Crear transferencia de retorno:
   - Origen: WH-CUZ
   - Destino: WH-CENTRAL
   - Cantidad: 15 teclados
3. Validar
4. Redistribuir desde Central a tiendas con mayor demanda
```

---

### Caso 3: Cierre de Mes - Inventario Físico
**Escenario:** Auditoría mensual de cada tienda

```
1. Ir a Inventario → Operaciones → Ajustes de Inventario
2. Crear ajuste para WH-QUIN
3. Contar físicamente productos en tienda
4. Ingresar cantidades reales
5. Validar ajuste
6. Ver diferencias (hurto, merma, errores)
```

---

## 📈 REPORTES CLAVE

### 1. Reporte de Valoración por Almacén
```
Inventario → Reportes → Valoración de Inventario
→ Agrupar por: Almacén
```

**Resultado:**
```
WH-CENTRAL: S/ 250,000
WH-QUIN:    S/  50,000
WH-RIV:     S/  50,000
WH-CUZ:     S/  50,000
TOTAL:      S/ 400,000
```

---

### 2. Reporte de Movimientos de Stock
```
Inventario → Reportes → Historial de Movimientos
→ Filtrar por: Ubicación = WH-RIV/Existencias
```

**Resultado:**
- Todas las entradas y salidas de Tienda Rivero
- Trazabilidad completa de transferencias

---

### 3. Reporte de Productos por Ubicación
```
Inventario → Reportes → Ubicaciones
→ Ver cantidades en cada ubicación física
```

---

## 🔧 PRÓXIMAS CONFIGURACIONES RECOMENDADAS

### Prioridad Alta:
1. **Configurar Series de Facturación por Tienda**
   - WH-QUIN: Serie F001
   - WH-RIV: Serie F002
   - WH-CUZ: Serie F003

2. **Configurar Equipos de Ventas por Tienda**
   - Equipo Quiñones
   - Equipo Rivero
   - Equipo Cuzco
   - Asignar vendedores a cada equipo

3. **Configurar Reglas de Reabastecimiento**
   - Stock mínimo y máximo por producto/tienda
   - Alertas automáticas

### Prioridad Media:
4. **Dashboard de Inventario**
   - Vista consolidada de stock por tienda
   - Alertas de stock bajo

5. **Punto de Venta (POS)**
   - Configurar TPV para ventas retail rápidas
   - Integrar con inventario de cada tienda

---

## 🐛 TROUBLESHOOTING

### Problema: No puedo crear transferencia entre almacenes
**Causa:** Permisos de usuario  
**Solución:**
```
Ajustes → Usuarios & Compañías → Usuarios
→ Editar usuario → Pestaña "Inventario"
→ Marcar: "Gestor de Inventario"
```

---

### Problema: El stock no se actualiza al validar transferencia
**Causa:** Base de datos bloqueada o transacción no confirmada  
**Solución:**
1. Cerrar todos los shells Python activos
2. Refrescar la página (F5)
3. Validar nuevamente

---

### Problema: Quiero ver stock consolidado de todas las tiendas
**Solución:**
```
Inventario → Productos → Productos
→ Seleccionar producto → Botón "A mano"
→ Ver cantidades sumadas de todos los almacenes
```

---

## 📚 RECURSOS

### Videos útiles:
- PETI Soluciones: "Gestión de Inventario Multi-Almacén"
- Odoo Official: "Multi-Warehouse Management"

### Documentación:
- Odoo 19 - Inventory Management
- Odoo 19 - Multi-Location & Multi-Warehouse

---

## ✅ RESUMEN DE CONFIGURACIÓN

| Aspecto | Estado | Detalles |
|---------|--------|----------|
| **Almacenes Creados** | ✅ | 4 almacenes (1 central + 3 tiendas) |
| **Stock Inicial** | ✅ | 100 unid. central + 20 unid/tienda |
| **Transferencias** | ✅ | Configurado manualmente |
| **Rutas Automáticas** | ⏳ | Pendiente (reglas de reabastecimiento) |
| **Series por Tienda** | ⏳ | Pendiente |
| **Equipos de Venta** | ⏳ | Pendiente |

---

**Última Actualización:** 2026-01-26 15:41  
**Estado:** ✅ Operativo - Listo para transferencias manuales
