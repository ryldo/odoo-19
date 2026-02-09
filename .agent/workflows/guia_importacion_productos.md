# 📦 GUÍA DE IMPORTACIÓN DE PRODUCTOS - PERÚ

**Base de Datos:** `upgrade`  
**Fecha:** 2026-01-26  
**Datos disponibles:** Código, Nombre, Stock, Precio Venta, Precio Compra

---

## 📊 ESTRUCTURA DE TU ARCHIVO

### Datos que tienes:
- ✅ **Referencia** (Código del producto)
- ✅ **Nombre** del producto
- ✅ **Stock** (cantidad disponible)
- ✅ **Precio de Venta**
- ✅ **Precio de Compra**

### Datos que necesitas agregar:
- ⚠️ **Impuestos** (IGV 18% para Perú)
- ⚠️ **Categoría** (opcional pero recomendado)
- ⚠️ **Tipo de Producto** (Almacenable, Consumible o Servicio)

---

## 📋 FORMATO DEL ARCHIVO

### Opción A: Formato Simple (Excel/CSV)

```csv
Referencia,Nombre,Precio Venta,Precio Compra,Stock,Tipo
PROD001,Laptop HP Pavilion 15,2500.00,2000.00,50,Almacenable
PROD002,Mouse Logitech,45.00,30.00,100,Almacenable
SERV001,Instalación,150.00,0.00,0,Servicio
```

### Opción B: Formato Completo (con Impuestos)

```csv
Referencia,Nombre,Precio Venta,Precio Compra,Stock,Impuestos Venta,Impuestos Compra,Categoría
PROD001,Laptop HP,2500.00,2000.00,50,IGV 18%,IGV 18% (Compras),Productos Almacenables
PROD002,Mouse,45.00,30.00,100,IGV 18%,IGV 18% (Compras),Productos Almacenables
```

---

## 🎯 PASO A PASO: IMPORTACIÓN DE PRODUCTOS

### **PASO 1: Preparar tu archivo Excel**

Crea una hoja de Excel con estas columnas:

| Referencia | Nombre | Precio Venta | Precio Compra | Stock | Tipo |
|------------|--------|--------------|---------------|-------|------|
| PROD001 | Laptop HP | 2500.00 | 2000.00 | 50 | Almacenable |
| PROD002 | Mouse Logitech | 45.00 | 30.00 | 100 | Almacenable |

**Tipos de Producto:**
- **Almacenable:** Productos físicos con control de stock
- **Consumible:** Productos que no requieren tracking de stock
- **Servicio:** Trabajos o servicios (sin stock)

---

### **PASO 2: Guardar como CSV**

```
Archivo → Guardar Como → Tipo: CSV (delimitado por comas)
```

---

### **PASO 3: Acceder a Odoo**

```
1. URL: http://localhost:8069
2. Base de datos: upgrade
3. Usuario: admin / admin
4. Ve a: Inventario → Productos
```

---

### **PASO 4: Iniciar Importación**

```
1. Clic en botón "Favoritos" (⚙️)
2. Seleccionar "Importar registros"
3. Cargar tu archivo CSV
```

---

### **PASO 5: Mapear Columnas**

Asegúrate de mapear correctamente:

| Tu Columna | → | Campo de Odoo |
|------------|---|---------------|
| Referencia | → | **Referencia interna** |
| Nombre | → | **Nombre** |
| Precio Venta | → | **Precio de venta** |
| Precio Compra | → | **Coste** |
| Stock | → | **A mano** (Cantidad disponible) |
| Tipo | → | **Tipo de producto** |

---

### **PASO 6: Configurar Impuestos (IMPORTANTE para Perú)**

**Opción A: Durante la importación**

Si tu CSV NO tiene columna de impuestos, después de importar:
1. Ve a Inventario → Productos
2. Selecciona todos los productos (checkbox)
3. Acción → "Establecer impuestos"
4. Selecciona: **IGV 18%**

**Opción B: En el mapeo**

Si agregaste columna "Impuestos Venta" en tu CSV:
1. Mapear: "Impuestos Venta" → **Impuestos de cliente**
2. El valor debe ser exactamente: **"IGV 18%"**

---

## ⚙️ CONFIGURACIONES ESPECIALES

### 1. Stock por Almacén (Avanzado)

Si quieres importar stock diferente en cada almacén:

**Crear un archivo POR ALMACÉN:**

```csv
Referencia,Stock,Almacén
PROD001,100,WH-CENTRAL/Existencias
PROD001,20,WH-QUIN/Existencias
PROD001,20,WH-RIV/Existencias
PROD001,20,WH-CUZ/Existencias
```

**Importar en:** Inventario → Configuración → Ajustes de Inventario

---

### 2. Categorías de Productos

**Categorías recomendadas:**
- Productos Almacenables
- Servicios
- Consumibles
- Combustibles (si usas ese módulo)

**Crear antes de importar:**
```
Inventario → Configuración → Categorías de Producto → Crear
```

---

### 3. Unidades de Medida

Por defecto Odoo usa "Unidades", pero puedes cambiar:
- Kilogramos (KG)
- Litros (L)
- Metros (M)
- Cajas
- Paquetes

---

## 🔧 FORMATO TÉCNICO PARA ODOO

Si quieres usar el formato directo de Odoo (más avanzado):

```csv
default_code,name,list_price,standard_price,qty_available,type,categ_id/id,taxes_id/id,supplier_taxes_id/id
PROD001,Laptop HP,2500.00,2000.00,50,product,product.product_category_all,__export__.account_tax_1,__export__.account_tax_2
```

**Campos técnicos:**
- `default_code`: Referencia interna
- `name`: Nombre del producto
- `list_price`: Precio de venta
- `standard_price`: Costo del producto
- `qty_available`: Stock (solo lectura, usar ajuste de inventario)
- `type`: `product` (almacenable), `consu` (consumible), `service` (servicio)
- `categ_id/id`: ID de la categoría
- `taxes_id/id`: Impuestos de venta (usar nombre del impuesto: "IGV 18%")
- `supplier_taxes_id/id`: Impuestos de compra

---

## ⚠️ ERRORES COMUNES Y SOLUCIONES

### Error: "El campo 'Tipo de producto' es obligatorio"

**Causa:** No especificaste el tipo  
**Solución:** Agrega columna "Tipo" con valores:
- Almacenable
- Consumible
- Servicio

### Error: "No se puede actualizar el stock directamente"

**Causa:** `qty_available` es un campo calculado  
**Solución:** 
1. Importa productos SIN la columna de stock
2. Después importa el stock usando "Ajustes de Inventario"

### Error: "El impuesto 'IGV 18%' no existe"

**Causa:** El nombre del impuesto no coincide  
**Solución:** 
1. Ve a Contabilidad → Configuración → Impuestos
2. Verifica el nombre exacto del impuesto
3. Usa ese nombre en tu CSV

### Error: "Referencia duplicada"

**Causa:** Ya existe un producto con ese código  
**Solución:**
- Marca "Actualizar registros existentes"
- O cambia las referencias duplicadas

---

## 🚀 MÉTODO RECOMENDADO: 2 PASOS

### **PASO 1: Importar Productos Base**

Archivo con:
- Referencia
- Nombre  
- Precio Venta
- Precio Compra
- Tipo

### **PASO 2: Ajustar Stock por Almacén**

```
Inventario → Operaciones → Ajustes de Inventario → Crear
→ Seleccionar productos
→ Ingresar cantidades por almacén
→ Aplicar
```

---

## 📋 PLANTILLAS CREADAS

He creado una plantilla lista para usar:

**Ubicación:**
```
C:\Program Files\Odoo 19.0.20251210\.agent\workflows\plantilla_productos_simple.csv
```

**Contenido de ejemplo:**
```csv
Referencia,Nombre,Precio Venta,Precio Compra,Stock,Tipo
PROD001,Laptop HP Pavilion 15,2500.00,2000.00,50,Almacenable
PROD002,Mouse Logitech,45.00,30.00,100,Almacenable
SERV001,Instalación,150.00,0.00,0,Servicio
```

---

## ✅ CHECKLIST ANTES DE IMPORTAR

- [ ] Archivo en formato CSV o XLSX
- [ ] Columna "Referencia" (códigos únicos)
- [ ] Columna "Nombre" (sin duplicados)
- [ ] Precios numéricos (usar punto decimal: 2500.00)
- [ ] Stock solo para productos almacenables
- [ ] Tipo de producto definido
- [ ] OPCIONAL: Columna de impuestos (IGV 18%)
- [ ] OPCIONAL: Columna de categoría

---

## 🎯 DESPUÉS DE IMPORTAR

### 1. Verificar Impuestos

```
Inventario → Productos → Productos
→ Abrir cualquier producto
→ Pestaña "Ventas" → Verificar "Impuestos de cliente": IGV 18%
→ Pestaña "Compras" → Verificar "Impuestos de proveedor": IGV 18%
```

### 2. Verificar Stock por Almacén

```
Inventario → Productos → Productos
→ Seleccionar producto → Botón "A mano"
→ Ver cantidades por ubicación:
  - WH-CENTRAL/Existencias: XX unidades
  - WH-QUIN/Existencias: XX unidades
  - etc.
```

### 3. Configurar Imágenes (Opcional)

```
Puede hacerse manualmente después de importar
O usar un script Python para subir imágenes masivamente
```

---

## 🔄 IMPORTACIÓN DE STOCK POR ALMACÉN

Si tienes stock diferente en cada almacén, crea este archivo:

```csv
Producto/Referencia interna,Ubicación,Cantidad
PROD001,WH-CENTRAL/Existencias,100
PROD001,WH-QUIN/Existencias,20
PROD001,WH-RIV/Existencias,20
PROD001,WH-CUZ/Existencias,20
PROD002,WH-CENTRAL/Existencias,200
PROD002,WH-QUIN/Existencias,50
```

**Importar en:**
```
Inventario → Operaciones → Ajustes de Inventario → Importar
```

---

## 💡 CONSEJOS PRO

### 1. Importar en lotes
- Si tienes > 100 productos, divide en archivos de 50-100
- Verifica cada lote antes de continuar

### 2. Usar categorías
- Agrupa productos en categorías antes de importar
- Facilita reportes y búsquedas

### 3. Referencias únicas
- Usa códigos de barras si los tienes
- O crea tu propio sistema: PROD001, PROD002, etc.

### 4. Precios sin IGV
- En Perú, los precios se manejan CON IGV incluido
- Odoo calcula automáticamente el desglose

### 5. Backup antes de importar
- Haz un respaldo de la base de datos
- Prueba con pocos productos primero

---

## 🐛 SCRIPT PARA IMPORTACIÓN MASIVA

Si prefieres automatizar, puedo crear un script Python que:
1. Lee tu Excel
2. Valida los datos
3. Crea productos en Odoo
4. Configura impuestos automáticamente
5. Ajusta stock por almacén

---

**Última Actualización:** 2026-01-26 16:29  
**Estado:** ✅ Listo para importar productos
