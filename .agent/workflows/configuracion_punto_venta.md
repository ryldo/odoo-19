# 🛒 CONFIGURACIÓN DEL PUNTO DE VENTA (POS) - RETAIL

**Base de Datos:** `upgrade`  
**Fecha:** 2026-01-26  
**TPVs Configurados:** 3 (Quiñones, Rivero, Cuzco)

---

## ✅ PUNTOS DE VENTA CONFIGURADOS

### 📱 TPV Tienda Quiñones
- **Almacén Vinculado:** WH-QUIN (Tienda Quiñones)
- **Lista de Precios:** Lista de Precios Público
- **Métodos de Pago:** Efectivo, Tarjeta (Banco)
- **Uso:** Ventas retail en tienda Quiñones

### 📱 TPV Tienda Rivero
- **Almacén Vinculado:** WH-RIV (Tienda Rivero)
- **Lista de Precios:** Lista de Precios Público
- **Métodos de Pago:** Efectivo, Tarjeta (Banco)
- **Uso:** Ventas retail en tienda Rivero

### 📱 TPV Tienda Cuzco
- **Almacén Vinculado:** WH-CUZ (Tienda Cuzco)
- **Lista de Precios:** Lista de Precios Público
- **Métodos de Pago:** Efectivo, Tarjeta (Banco)
- **Uso:** Ventas retail en tienda Cuzco

---

## 🚀 CÓMO USAR EL PUNTO DE VENTA

### **PASO 1: Acceder al POS**

```
1. URL: http://localhost:8069
2. Base de datos: upgrade
3. Usuario: admin / admin
4. Menú: Punto de Venta
```

---

### **PASO 2: Abrir una Sesión de Caja**

```
1. En el módulo "Punto de Venta"
2. Seleccionar el TPV deseado (ej: TPV Tienda Quiñones)
3. Clic en "Nueva Sesión"
4. Ingresar el efectivo inicial (ejemplo: S/ 200.00)
5. Clic en "Abrir Sesión"
```

**Estado de la sesión:**
- 🟢 **Abierta:** Se pueden registrar ventas
- 🔴 **Cerrada:** No se pueden registrar ventas

---

### **PASO 3: Registrar una Venta**

```
1. Con la sesión abierta, clic en "Nueva orden"
2. Se abre la interfaz del TPV
3. Seleccionar productos:
   - Clic en el producto para agregarlo
   - Ajustar cantidad si es necesario
4. Seleccionar cliente (opcional pero recomendado para facturas)
5. Clic en "Pago"
6. Seleccionar método de pago:
   - Efectivo
   - Tarjeta
7. Ingresar monto recibido
8. Clic en "Validar"
9. Imprimir ticket/factura
```

---

### **PASO 4: Cerrar la Sesión de Caja**

```
1. Al final del día, ir a: Punto de Venta
2. Seleccionar la sesión activa
3. Clic en "Cerrar Sesión"
4. Verificar el reporte de conteo de efectivo:
   - Efectivo esperado vs. efectivo contado
   - Diferencias (si las hay)
5. Clic en "Cerrar y Publicar Asiento"
```

---

## 📊 FLUJO COMPLETO DE TRABAJO

### Flujo Diario en Tienda

```
Mañana:
1. Cajero ingresa a Odoo
2. Abre sesión en su TPV (ej: TPV Tienda Quiñones)
3. Ingresa efectivo inicial (fondo de caja)
4. Comienza a atender clientes

Durante el día:
5. Por cada venta:
   - Seleccionar productos
   - Seleccionar cliente (si es factura)
   - Cobrar (Efectivo o Tarjeta)
   - Entregar ticket/boleta/factura

Tarde/Noche:
6. Cerrar sesión
7. Contar efectivo
8. Generar reporte de cierre
9. Depositar efectivo en caja fuerte
```

---

## 🎯 TIPOS DE COMPROBANTES

### Boleta de Venta (Para clientes sin RUC)
```
1. En el TPV, NO seleccionar cliente
2. O seleccionar un cliente con DNI
3. Al pagar, automáticamente genera Boleta (B001-XXXXXXXX)
4. Imprime ticket con datos mínimos
```

### Factura Electrónica (Para clientes con RUC)
```
1. En el TPV, seleccionar cliente con RUC
2. Al pagar, genera Factura (F001-XXXXXXXX)
3. Calcula IGV 18% automáticamente
4. Genera código QR para SUNAT
5. Imprime factura completa
```

---

## ⚙️ CONFIGURACIONES AVANZADAS

### 1. Configurar Productos Disponibles en el POS

Por defecto, TODOS los productos están disponibles. Para limitar:

```
Punto de Venta → Configuración → Puntos de Venta
→ Seleccionar TPV (ej: TPV Tienda Quiñones)
→ Pestaña "Productos"
→ Marcar "Limitar categorías disponibles"
→ Seleccionar categorías deseadas
```

**Ejemplo:** Solo mostrar "Productos Almacenables" en el TPV

---

### 2. Configurar Descuentos Globales

```
Punto de Venta → Configuración → Puntos de Venta
→ Seleccionar TPV
→ Pestaña "Precios"
→ Marcar "Descuentos"
→ Guardar
```

Ahora en el TPV aparecerá un botón de "Descuento" para aplicar % de descuento.

---

### 3. Configurar Impresora Térmica (Tickets)

```
Punto de Venta → Configuración → Puntos de Venta
→ Seleccionar TPV
→ Pestaña "Dispositivos"
→ Marcar "Impresora de recibos"
→ Configurar IP de la impresora térmica
```

**Modelos compatibles:**
- Epson TM-T20
- Star TSP100
- Cualquier impresora compatible con ESC/POS

---

### 4. Vincular Vendedores a cada TPV

```
Ajustes → Usuarios y Compañías → Usuarios
→ Editar usuario del cajero
→ Pestaña "Punto de Venta"
→ Asignar "Puntos de venta permitidos"
→ Seleccionar: TPV Tienda Quiñones (por ejemplo)
```

**Resultado:** Ese usuario solo verá y podrá operar ese TPV específico.

---

## 📈 REPORTES IMPORTANTES

### 1. Reporte de Ventas por TPV

```
Punto de Venta → Reportes → Órdenes
→ Filtrar por: Punto de Venta = TPV Tienda Quiñones
→ Agrupar por: Vendedor, Producto, Día
```

**Información que obtienes:**
- Total de ventas por día
- Productos más vendidos
- Método de pago más usado
- Vendedor con más ventas

---

### 2. Reporte de Sesiones de Caja

```
Punto de Venta → Sesiones
→ Filtrar por: Punto de Venta, Fecha
```

**Información:**
- Efectivo inicial
- Efectivo final
- Total de ventas
- Diferencias de caja
- Estado de la sesión

---

### 3. Reporte de Cierre Diario (Z-Report)

Al cerrar una sesión, se genera automáticamente:
- Total de ventas del día
- Desglose por método de pago
- Desglose por impuestos (IGV)
- Cantidad de tickets emitidos
- Efectivo en caja

---

## 🔧 INTEGRACIONES

### 1. Integración con Inventario

✅ **Automática:** Al vender un producto en el POS:
- Se descuenta automáticamente del stock del almacén vinculado
- Se genera un movimiento de stock
- Se actualiza la valoración de inventario

**Ejemplo:**
```
Venta en TPV Tienda Quiñones:
- Producto: Laptop HP (1 unidad)
- Acción automática:
  → Stock WH-QUIN/Existencias: 20 → 19
  → Se registra movimiento de salida
```

---

### 2. Integración con Contabilidad

✅ **Automática:** Al cerrar la sesión:
- Se genera asiento contable automático
- Se registran los ingresos por método de pago
- Se calculan impuestos (IGV)

**Asiento típico:**
```
Cuenta                    | Débito   | Crédito
--------------------------|----------|----------
Efectivo en Caja          | 1,180.00 |
Banco (Tarjetas)          | 2,360.00 |
  Ventas                  |          | 3,000.00
  IGV por Pagar           |          | 540.00
```

---

### 3. Integración con Facturación Electrónica (SUNAT)

⏳ **Pendiente de configurar:**
- Vincular certificado digital al POS
- Configurar envío automático de XML a SUNAT
- Generar CDR (Constancia de Recepción)

**Para activar:**
Revisar la guía: `/configuracion_certificado_digital`

---

## 💡 CONSEJOS PRO

### 1. Usar Sesiones Múltiples por Día

Si tienes turnos (mañana/tarde):
```
- Sesión 1: Cajero A (8am - 2pm)
- Sesión 2: Cajero B (2pm - 8pm)
```

Cada uno cierra su propia sesión al terminar su turno.

---

### 2. Nombrar Sesiones con Fecha

Al abrir sesión, usa nombres descriptivos:
```
- "Sesión Quiñones 2026-01-26 Mañana"
- "Sesión Rivero 2026-01-26 Tarde"
```

Facilita la identificación en reportes.

---

### 3. Hacer Conteo de Caja a Ciegas

Al cerrar sesión, NO mires el total esperado:
1. Cuenta físicamente el efectivo
2. Ingresa el monto contado
3. Deja que Odoo calcule la diferencia

Si hay diferencias, investiga inmediatamente.

---

### 4. Usar Categorías de Productos

Organiza productos en categorías para el TPV:
```
- Computadoras
- Accesorios
- Servicios
```

Facilita la búsqueda en la interfaz del POS.

---

## 🐛 PROBLEMAS COMUNES

### Error: "No se puede abrir sesión"

**Causa:** Ya hay una sesión abierta en ese TPV  
**Solución:**
1. Ir a: Punto de Venta → Sesiones
2. Buscar sesión en estado "Abierta"
3. Cerrarla o continuar con esa sesión

---

### Error: "Producto sin stock"

**Causa:** El almacén vinculado no tiene inventario  
**Solución:**
1. Verificar stock en: Inventario → Productos
2. Hacer transferencia desde Almacén Central
3. O hacer ajuste de inventario

---

### Error: "No se puede validar el pago"

**Causa:** Falta configurar método de pago  
**Solución:**
1. Punto de Venta → Configuración → Puntos de Venta
2. Editar el TPV
3. Pestaña "Pagos" → Verificar que Efectivo/Tarjeta estén activos

---

## 📋 CHECKLIST DE OPERACIÓN DIARIA

### Al Abrir Tienda:
- [ ] Encender computadora
- [ ] Acceder a Odoo
- [ ] Abrir sesión de POS
- [ ] Ingresar fondo de caja (efectivo inicial)
- [ ] Verificar que hay rollo de papel en impresora térmica

### Durante el Día:
- [ ] Registrar TODAS las ventas en el POS
- [ ] Solicitar RUC a clientes que quieran factura
- [ ] Entregar comprobante a cada cliente
- [ ] Verificar stock periódicamente

### Al Cerrar Tienda:
- [ ] No aceptar más ventas
- [ ] Cerrar sesión de POS
- [ ] Contar efectivo físicamente
- [ ] Ingresar monto contado en Odoo
- [ ] Revisar diferencias (si las hay)
- [ ] Generar reporte de cierre
- [ ] Depositar efectivo en caja fuerte
- [ ] Apagar computadora

---

## 🎯 PRÓXIMOS PASOS

### 1. Capacitar al Personal
- Entrenar cajeros en el uso del TPV
- Practicar aperturas y cierres de sesión
- Simular ventas de prueba

### 2. Configurar Hardware
- Instalar impresoras térmicas
- Configurar lectores de código de barras
- Probar cajones de dinero automáticos

### 3. Personalizar Tickets
- Agregar logo de la empresa
- Personalizar mensaje de pie de página
- Configurar formato de impresión

### 4. Activar Facturación Electrónica
- Cargar certificado digital
- Configurar envío a SUNAT
- Probar emisión de facturas/boletas

---

## 📞 SOPORTE

Para dudas sobre el POS:
1. Revisar esta guía
2. Consultar: `/configuracion_multi_almacen` (para entender el flujo de inventario)
3. Consultar: `/configuracion_certificado_digital` (para facturación electrónica)

---

**Última Actualización:** 2026-01-26 17:02  
**Estado:** ✅ Operativo - Listo para ventas retail
