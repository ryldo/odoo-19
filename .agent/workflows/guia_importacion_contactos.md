# 📇 GUÍA DE IMPORTACIÓN DE CONTACTOS - PERÚ

**Base de Datos:** `upgrade`  
**Fecha:** 2026-01-26  
**Datos disponibles:** Nombre + DNI/RUC

---

## 🎯 OPCIONES DE IMPORTACIÓN

### **OPCIÓN 1: Interfaz Web de Odoo** ⭐ RECOMENDADO
- ✅ Fácil y visual
- ✅ No requiere conocimientos técnicos
- ✅ Validación automática

### **OPCIÓN 2: Script Python**
- ✅ Para grandes volúmenes (>100 contactos)
- ✅ Validación personalizada
- ✅ Enriquecimiento con API SUNAT

---

## 📊 FORMATO DEL ARCHIVO

### Estructura Mínima (CSV o Excel)

```csv
Nombre,DNI/RUC,Tipo,Es Cliente,Es Proveedor
Juan Pérez García,12345678,DNI,Sí,No
María López Sánchez,87654321,DNI,Sí,No
Comercial Los Andes S.A.C.,20100070970,RUC,Sí,No
Distribuidora del Sur E.I.R.L.,20100170681,RUC,Sí,Sí
Pedro Martínez,45678912,DNI,No,Sí
```

### Estructura para Odoo (formato técnico)

```csv
name,vat,l10n_latam_identification_type_id/id,country_id/id,customer_rank,supplier_rank
Juan Pérez García,12345678,base.it_dni,base.pe,1,0
Comercial Los Andes S.A.C.,20100070970,base.it_ruc,base.pe,1,0
```

**Explicación de columnas:**
- `name`: Nombre completo o razón social
- `vat`: Número de DNI (8 dígitos) o RUC (11 dígitos)
- `l10n_latam_identification_type_id/id`: 
  - `base.it_dni` para DNI
  - `base.it_ruc` para RUC
- `country_id/id`: `base.pe` (Perú)
- `customer_rank`: `1` si es cliente, `0` si no
- `supplier_rank`: `1` si es proveedor, `0` si no

---

## 📝 PASO A PASO: IMPORTACIÓN DESDE INTERFAZ WEB

### **Paso 1: Preparar tu archivo**

1. Abre Excel o Google Sheets
2. Crea una tabla con estas columnas:

| Nombre | DNI/RUC | Tipo | Es Cliente | Es Proveedor |
|--------|---------|------|------------|--------------|
| Juan Pérez | 12345678 | DNI | Sí | No |
| Empresa S.A.C. | 20100070970 | RUC | Sí | No |

3. Guarda como **CSV** (separado por comas) o **XLSX**

---

### **Paso 2: Acceder a Odoo**

```
URL: http://localhost:8069
Base de Datos: upgrade
Usuario: admin / admin
```

---

### **Paso 3: Ir al módulo de Contactos**

```
Menú Principal → Contactos
```

---

### **Paso 4: Iniciar Importación**

1. Haz clic en el botón **⚙️ Favoritos** (arriba a la derecha)
2. Selecciona **"Importar registros"**
3. Aparecerá el asistente de importación

---

### **Paso 5: Cargar tu archivo**

1. Haz clic en **"Cargar archivo"**
2. Selecciona tu archivo CSV o XLSX
3. Odoo leerá automáticamente las columnas

---

### **Paso 6: Mapear las columnas**

Odoo intentará detectar automáticamente las columnas. Verifica este mapeo:

| Tu Columna | Campo de Odoo | Observaciones |
|------------|---------------|---------------|
| Nombre | `Nombre` | Debe mapearse automáticamente |
| DNI/RUC | `NIF/NIT` | Campo "vat" en Odoo |
| Tipo | `Tipo de documento` | DNI o RUC |
| Es Cliente | `Es un cliente` | Marcar checkbox |
| Es Proveedor | `Es un proveedor` | Marcar checkbox |

**Importante:** 
- Si tienes DNI y RUC mezclados, crea **dos importaciones separadas** (una para DNI, otra para RUC)
- O usa el formato técnico avanzado con la columna `l10n_latam_identification_type_id/id`

---

### **Paso 7: Configurar opciones de importación**

1. **País:** Selecciona "Perú" por defecto
2. **Tipo de documento:** 
   - Si todos son DNI: Selecciona "DNI"
   - Si todos son RUC: Selecciona "RUC"
   - Si están mezclados: Usa la columna de mapeo

3. **Validar duplicados:**
   - Marca "Actualizar registros existentes" si quieres sobrescribir
   - O marca "Omitir registros duplicados"

---

### **Paso 8: Probar importación**

1. Haz clic en **"Probar"**
2. Odoo procesará las primeras filas
3. Revisa si hay errores:
   - ❌ RUC inválido
   - ❌ DNI con más de 8 dígitos
   - ❌ Campos obligatorios vacíos

4. Corrige los errores en tu archivo y vuelve a cargar

---

### **Paso 9: Importar**

1. Si la prueba fue exitosa, haz clic en **"Importar"**
2. Espera a que se complete el proceso
3. Verás un mensaje de confirmación: "X registros importados"

---

### **Paso 10: Verificar**

1. Ve a **Contactos → Contactos**
2. Verifica que tus contactos aparezcan correctamente
3. Abre algunos al azar para confirmar:
   - ✅ Nombre correcto
   - ✅ DNI/RUC correcto
   - ✅ Tipo de documento correcto
   - ✅ "Es cliente" o "Es proveedor" marcado

---

## 🚀 OPCIÓN 2: IMPORTACIÓN CON SCRIPT PYTHON

### Ventajas:
- Validación automática de RUC/DNI
- Manejo de grandes volúmenes (>1000 contactos)
- Logs detallados de errores
- Posibilidad de enriquecer con API SUNAT (nombre oficial, dirección)

### Código para importar desde CSV:

```python
import csv
from odoo import api, SUPERUSER_ID

def importar_contactos(csv_file_path):
    with api.Environment.manage():
        env = api.Environment(cr, SUPERUSER_ID, {})
        
        with open(csv_file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                nombre = row['Nombre']
                documento = row['DNI/RUC'].strip()
                tipo = row['Tipo'].upper()
                es_cliente = row['Es Cliente'].lower() in ['sí', 'si', '1', 'true']
                es_proveedor = row['Es Proveedor'].lower() in ['sí', 'si', '1', 'true']
                
                # Validar tipo de documento
                if tipo == 'DNI' and len(documento) != 8:
                    print(f"❌ DNI inválido para {nombre}: {documento}")
                    continue
                
                if tipo == 'RUC' and len(documento) != 11:
                    print(f"❌ RUC inválido para {nombre}: {documento}")
                    continue
                
                # Buscar tipo de documento en Odoo
                if tipo == 'DNI':
                    doc_type = env.ref('l10n_latam_base.it_dni')
                else:
                    doc_type = env.ref('l10n_latam_base.it_ruc')
                
                # Verificar si ya existe
                existing = env['res.partner'].search([('vat', '=', documento)], limit=1)
                
                if existing:
                    print(f"⏭  Ya existe: {nombre} ({documento})")
                    continue
                
                # Crear contacto
                env['res.partner'].create({
                    'name': nombre,
                    'vat': documento,
                    'l10n_latam_identification_type_id': doc_type.id,
                    'country_id': env.ref('base.pe').id,
                    'customer_rank': 1 if es_cliente else 0,
                    'supplier_rank': 1 if es_proveedor else 0,
                })
                
                print(f"✅ Importado: {nombre} ({documento})")
        
        env.cr.commit()
        print("\n🎉 Importación completada")

# Uso:
# importar_contactos('C:/ruta/a/tu/archivo/contactos.csv')
```

---

## 🔍 VALIDACIÓN DE DNI/RUC

### Reglas de SUNAT:

**DNI (Documento Nacional de Identidad):**
- Exactamente 8 dígitos numéricos
- Ejemplo válido: `12345678`
- Ejemplo inválido: `1234567` (solo 7 dígitos)

**RUC (Registro Único de Contribuyentes):**
- Exactamente 11 dígitos numéricos
- Primeros 2 dígitos indican el tipo:
  - `10`: Persona Natural
  - `15`: Persona Natural No Domiciliada
  - `17`: Persona Natural con Negocio Unipersonal
  - `20`: Persona Jurídica (Empresas)
- Ejemplo válido: `20100070970`
- Ejemplo inválido: `2010007097` (solo 10 dígitos)

### Script de validación:

```python
def validar_documento(doc, tipo):
    if tipo == 'DNI':
        if len(doc) == 8 and doc.isdigit():
            return True
        return False
    
    if tipo == 'RUC':
        if len(doc) == 11 and doc.isdigit():
            # Validar primer dígito
            if doc[0:2] in ['10', '15', '17', '20']:
                return True
        return False
    
    return False

# Uso:
# validar_documento('12345678', 'DNI')  → True
# validar_documento('20100070970', 'RUC')  → True
# validar_documento('1234567', 'DNI')  → False
```

---

## 🌐 ENRIQUECIMIENTO CON API SUNAT (Opcional)

Si quieres obtener automáticamente la **razón social oficial** y **dirección** desde SUNAT:

### Opción A: API Pública de SUNAT
```python
import requests

def consultar_ruc_sunat(ruc):
    url = f"https://api.apis.net.pe/v1/ruc?numero={ruc}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        return {
            'nombre_oficial': data.get('nombre'),
            'direccion': data.get('direccion'),
            'estado': data.get('estado'),
        }
    return None

# Uso:
# info = consultar_ruc_sunat('20100070970')
# print(info['nombre_oficial'])
```

### Opción B: Selenium (scraping SUNAT)
Para casos donde no hay API disponible

---

## 📋 PLANTILLA DE IMPORTACIÓN

He creado una plantilla lista para usar:

**Ubicación:**
```
C:\Program Files\Odoo 19.0.20251210\.agent\workflows\plantilla_importacion_contactos.csv
```

**Contenido:**
```csv
name,vat,l10n_latam_identification_type_id/id,country_id/id,customer_rank,supplier_rank
Juan Pérez García,12345678,base.it_dni,base.pe,1,0
María López Sánchez,87654321,base.it_dni,base.pe,1,0
Comercial Los Andes S.A.C.,20100070970,base.it_ruc,base.pe,1,0
```

**Cómo usarla:**
1. Abre el archivo con Excel
2. Reemplaza los datos de ejemplo con tus contactos
3. Guarda como CSV
4. Importa desde Odoo

---

## 🐛 ERRORES COMUNES Y SOLUCIONES

### Error: "El RUC/DNI ya existe"
**Causa:** Ya hay un contacto con ese documento  
**Solución:** 
- Verifica en Contactos si ya existe
- O marca "Actualizar registros existentes"

### Error: "Tipo de documento inválido"
**Causa:** El campo de tipo no se mapeó correctamente  
**Solución:** 
- Usa el formato técnico: `base.it_dni` o `base.it_ruc`
- O separa en dos archivos (uno DNI, otro RUC)

### Error: "NIF/NIT tiene formato inválido"
**Causa:** DNI/RUC con longitud incorrecta  
**Solución:**
- DNI debe tener 8 dígitos
- RUC debe tener 11 dígitos
- Remover espacios, guiones o caracteres especiales

### Error: "Falta el campo obligatorio: País"
**Causa:** No se especificó el país  
**Solución:**
- Agregar columna `country_id/id` con valor `base.pe`
- O configurar Perú como país por defecto antes de importar

---

## ✅ CHECKLIST ANTES DE IMPORTAR

- [ ] Archivo está en formato CSV o XLSX
- [ ] Columna "Nombre" está completa (sin vacíos)
- [ ] DNIs tienen exactamente 8 dígitos
- [ ] RUCs tienen exactamente 11 dígitos
- [ ] No hay duplicados en el archivo
- [ ] Definiste si son clientes, proveedores o ambos
- [ ] Creaste una copia de respaldo del archivo original

---

## 🎯 PRÓXIMOS PASOS DESPUÉS DE IMPORTAR

1. **Enriquecer datos:**
   - Agregar direcciones
   - Agregar teléfonos
   - Agregar emails

2. **Configurar categorías:**
   - Clientes VIP
   - Clientes Retail
   - Proveedores Nacionales
   - Proveedores Importados

3. **Configurar listas de precios:**
   - Lista Mayorista
   - Lista Minorista
   - Lista Especial

4. **Integrar con ventas:**
   - Crear primera orden de venta
   - Generar factura electrónica con QR

---

**Última Actualización:** 2026-01-26 15:59  
**Estado:** ✅ Listo para importar contactos
