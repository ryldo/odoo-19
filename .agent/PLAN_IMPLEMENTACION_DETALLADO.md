# 🚀 PLAN DE IMPLEMENTACIÓN - MÓDULO CONTABILIDAD ODOO 19 COMMUNITY

## 📋 INFORMACIÓN DEL PROYECTO

**Proyecto:** Migración de módulo account_accountant (Odoo 18 Enterprise) a Odoo 19 Community
**Nombre del nuevo módulo:** `contabilidad`
**Ubicación destino:** `c:\Program Files\Odoo 19.0.20251210\server\custom_addons\contabilidad`
**Fecha de inicio:** 2026-02-04
**Estado:** PLANIFICACIÓN COMPLETADA

---

## 🎯 OBJETIVOS DEL PROYECTO

### Objetivo Principal
Crear un módulo de contabilidad avanzada para Odoo 19 Community que replique las funcionalidades principales del módulo Enterprise `account_accountant`, respetando las licencias y reescribiendo el código desde cero.

### Objetivos Específicos
1. ✅ Implementar gestión de años fiscales
2. ✅ Crear widget de reconciliación bancaria
3. ✅ Implementar modelos de reconciliación automática
4. ✅ Gestionar bloqueo de fechas contables
5. ✅ Proporcionar dashboard de contabilidad
6. ✅ Implementar wizards de reconciliación

---

## 📊 ARQUITECTURA DEL MÓDULO

### Estructura de Carpetas
```
contabilidad/
├── __init__.py
├── __manifest__.py
├── README.md
├── LICENSE
│
├── models/
│   ├── __init__.py
│   ├── account_fiscal_year.py
│   ├── bank_rec_widget.py
│   ├── bank_rec_widget_line.py
│   ├── account_reconcile_model.py
│   ├── account_reconcile_model_line.py
│   ├── account_move.py
│   ├── account_bank_statement.py
│   ├── account_payment.py
│   ├── account_account.py
│   ├── account_journal_dashboard.py
│   ├── account_tax.py
│   ├── account_chart_template.py
│   ├── res_company.py
│   ├── res_config_settings.py
│   ├── res_currency.py
│   ├── digest.py
│   └── ir_ui_menu.py
│
├── views/
│   ├── account_fiscal_year_views.xml
│   ├── bank_rec_widget_views.xml
│   ├── account_reconcile_views.xml
│   ├── account_reconcile_model_views.xml
│   ├── account_move_views.xml
│   ├── account_payment_views.xml
│   ├── account_account_views.xml
│   ├── account_journal_dashboard_views.xml
│   ├── res_config_settings_views.xml
│   ├── product_views.xml
│   ├── digest_views.xml
│   ├── report_invoice.xml
│   └── contabilidad_menuitems.xml
│
├── wizard/
│   ├── __init__.py
│   ├── account_change_lock_date.py
│   ├── account_change_lock_date_views.xml
│   ├── account_auto_reconcile_wizard.py
│   ├── account_auto_reconcile_wizard_views.xml
│   ├── account_reconcile_wizard.py
│   ├── account_reconcile_wizard_views.xml
│   ├── reconcile_model_wizard.py
│   └── reconcile_model_wizard_views.xml
│
├── security/
│   ├── contabilidad_security.xml
│   └── ir.model.access.csv
│
├── data/
│   ├── ir_cron.xml
│   ├── digest_data.xml
│   └── contabilidad_tour.xml
│
├── static/
│   ├── description/
│   │   ├── icon.png
│   │   └── index.html
│   │
│   └── src/
│       ├── js/
│       │   ├── tours/
│       │   │   └── contabilidad_tour.js
│       │   └── bank_rec_widget/
│       │       ├── bank_rec_widget.js
│       │       └── bank_rec_widget_line.js
│       │
│       ├── xml/
│       │   └── bank_rec_widget_templates.xml
│       │
│       ├── scss/
│       │   └── bank_rec_widget.scss
│       │
│       └── components/
│           └── bank_rec_widget/
│               ├── bank_rec_widget.js
│               └── bank_rec_widget.xml
│
├── tests/
│   ├── __init__.py
│   ├── test_fiscal_year.py
│   ├── test_bank_reconciliation.py
│   ├── test_reconcile_models.py
│   └── test_wizards.py
│
└── doc/
    ├── manual_usuario.md
    ├── manual_tecnico.md
    └── changelog.md
```

---

## 🔧 ESPECIFICACIONES TÉCNICAS

### Dependencias del Módulo
```python
'depends': [
    'account',           # Módulo base de contabilidad
    'mail',              # Sistema de mensajería (Community)
    'web',               # Framework web
    'base',              # Módulo base de Odoo
]
```

### Versión de Odoo
- **Mínima:** 19.0
- **Máxima:** 19.0
- **Licencia:** LGPL-3

### Base de Datos
- **PostgreSQL:** >= 12.0
- **Encoding:** UTF-8

---

## 📝 ESPECIFICACIÓN DE MODELOS

### 1. account.fiscal.year

**Descripción:** Gestión de años fiscales personalizados

**Campos:**
```python
name = fields.Char(string='Nombre', required=True)
date_from = fields.Date(string='Fecha Inicio', required=True)
date_to = fields.Date(string='Fecha Fin', required=True)
company_id = fields.Many2one('res.company', string='Compañía', required=True)
```

**Restricciones:**
- No solapamiento de fechas
- date_to > date_from
- Solo compañías padre

**Métodos:**
- `_check_dates()`: Validar fechas y solapamientos
- `name_get()`: Formato de nombre personalizado

---

### 2. bank.rec.widget

**Descripción:** Widget de reconciliación bancaria (Transient Model)

**Campos principales:**
```python
st_line_id = fields.Many2one('account.bank.statement.line')
partner_id = fields.Many2one('res.partner')
line_ids = fields.One2many('bank.rec.widget.line', 'wizard_id')
state = fields.Selection([('invalid', 'Inválido'), ('valid', 'Válido'), ('reconciled', 'Reconciliado')])
available_reco_model_ids = fields.Many2many('account.reconcile.model')
```

**Métodos clave:**
- `_compute_line_ids()`: Calcular líneas del widget
- `_lines_prepare_auto_balance_line()`: Crear línea de balance automático
- `_lines_load_new_amls()`: Cargar nuevas líneas contables
- `_lines_recompute_taxes()`: Recalcular impuestos
- `action_validate()`: Validar reconciliación

---

### 3. bank.rec.widget.line

**Descripción:** Líneas del widget de reconciliación (Transient Model)

**Campos principales:**
```python
wizard_id = fields.Many2one('bank.rec.widget')
flag = fields.Selection([
    ('liquidity', 'Liquidez'),
    ('auto_balance', 'Balance Automático'),
    ('manual', 'Manual'),
    ('aml', 'Línea Contable'),
    ('new_aml', 'Nueva Línea'),
    ('tax_line', 'Línea de Impuesto'),
    ('early_payment', 'Pronto Pago'),
    ('exchange_diff', 'Diferencia de Cambio')
])
account_id = fields.Many2one('account.account')
amount_currency = fields.Monetary()
balance = fields.Monetary()
```

---

### 4. account.reconcile.model (Extensión)

**Descripción:** Modelos de reconciliación automática

**Campos añadidos:**
```python
# Campos de matching
match_text_location_label = fields.Boolean()
match_text_location_note = fields.Boolean()
match_text_location_reference = fields.Boolean()
matching_order = fields.Selection([('old_first', 'Antiguos Primero'), ('new_first', 'Nuevos Primero')])
```

**Métodos añadidos:**
- `_apply_rules()`: Aplicar reglas de reconciliación
- `_is_applicable_for()`: Verificar aplicabilidad
- `_get_invoice_matching_amls_candidates()`: Obtener candidatos
- `_get_invoice_matching_st_line_tokens()`: Extraer tokens

---

## 🎨 ESPECIFICACIÓN DE VISTAS

### Vista de Años Fiscales

**Tipo:** Form + Tree + Search

**Características:**
- Formulario con validación de fechas
- Lista con filtros por compañía
- Búsqueda por nombre y fechas
- Botones de acción

---

### Vista del Widget de Reconciliación

**Tipo:** Form (Wizard)

**Características:**
- Vista compleja con múltiples secciones
- Líneas editables en tabla
- Botones de acción dinámicos
- Información de transacción
- Panel de sugerencias
- Aplicación de modelos de reconciliación

**Secciones:**
1. Información de la línea bancaria
2. Partner y datos de transacción
3. Líneas de reconciliación (editable)
4. Sugerencias automáticas
5. Modelos de reconciliación disponibles
6. Botones de acción

---

## 🔐 ESPECIFICACIÓN DE SEGURIDAD

### Grupos de Seguridad

```xml
<!-- Grupo básico de contabilidad -->
<record id="group_contabilidad_basic" model="res.groups">
    <field name="name">Contabilidad Básica</field>
    <field name="category_id" ref="base.module_category_accounting_accounting"/>
</record>

<!-- Grupo de administrador de contabilidad -->
<record id="group_contabilidad_manager" model="res.groups">
    <field name="name">Administrador de Contabilidad</field>
    <field name="category_id" ref="base.module_category_accounting_accounting"/>
    <field name="implied_ids" eval="[(4, ref('group_contabilidad_basic'))]"/>
</record>

<!-- Grupo de años fiscales -->
<record id="group_fiscal_year" model="res.groups">
    <field name="name">Gestión de Años Fiscales</field>
    <field name="category_id" ref="base.module_category_hidden"/>
</record>
```

### Permisos de Acceso

| Modelo | Grupo | Leer | Escribir | Crear | Eliminar |
|--------|-------|------|----------|-------|----------|
| account.fiscal.year | account_readonly | ✓ | ✗ | ✗ | ✗ |
| account.fiscal.year | contabilidad_manager | ✓ | ✓ | ✓ | ✓ |
| bank.rec.widget | account_user | ✓ | ✓ | ✓ | ✓ |
| bank.rec.widget.line | account_user | ✓ | ✓ | ✓ | ✓ |

---

## 🧪 PLAN DE PRUEBAS

### Pruebas Unitarias

1. **test_fiscal_year.py**
   - Creación de años fiscales
   - Validación de fechas
   - Detección de solapamientos
   - Restricciones de compañía

2. **test_bank_reconciliation.py**
   - Creación de widget
   - Cálculo de líneas
   - Balance automático
   - Validación de reconciliación

3. **test_reconcile_models.py**
   - Aplicación de reglas
   - Matching de facturas
   - Extracción de tokens
   - Tolerancia de pago

4. **test_wizards.py**
   - Cambio de fecha de bloqueo
   - Reconciliación automática
   - Reconciliación manual

### Pruebas de Integración

1. Flujo completo de reconciliación bancaria
2. Aplicación de modelos de reconciliación
3. Gestión de años fiscales
4. Bloqueo de períodos contables

### Pruebas de Interfaz

1. Navegación del widget
2. Edición de líneas
3. Aplicación de sugerencias
4. Validación de formularios

---

## 📅 CRONOGRAMA DETALLADO

### Semana 1: Estructura y Modelos Básicos

**Día 1-2:**
- ✅ Crear estructura de carpetas
- ✅ Configurar `__manifest__.py`
- ✅ Implementar `account.fiscal.year`
- ✅ Crear vistas básicas
- ✅ Configurar seguridad

**Día 3-4:**
- ✅ Implementar extensiones de `account.move`
- ✅ Implementar extensiones de `account.reconcile.model`
- ✅ Crear vistas de modelos de reconciliación

**Día 5:**
- ✅ Pruebas de modelos básicos
- ✅ Corrección de bugs
- ✅ Documentación inicial

---

### Semana 2: Widget de Reconciliación

**Día 1-2:**
- ✅ Implementar `bank.rec.widget`
- ✅ Implementar `bank.rec.widget.line`
- ✅ Lógica de cálculo de líneas

**Día 3-4:**
- ✅ Crear vistas del widget
- ✅ Implementar componentes JavaScript
- ✅ Integrar con backend

**Día 5:**
- ✅ Pruebas del widget
- ✅ Ajustes de interfaz
- ✅ Optimización

---

### Semana 3: Wizards y Funcionalidades Avanzadas

**Día 1-2:**
- ✅ Implementar wizards
- ✅ Crear vistas de wizards
- ✅ Lógica de negocio

**Día 3-4:**
- ✅ Implementar matching automático
- ✅ Implementar descuentos por pronto pago
- ✅ Gestión de diferencias de cambio

**Día 5:**
- ✅ Pruebas de wizards
- ✅ Integración completa
- ✅ Corrección de bugs

---

### Semana 4: Assets Web y Dashboard

**Día 1-2:**
- ✅ Implementar componentes JavaScript
- ✅ Crear templates XML
- ✅ Estilos CSS/SCSS

**Día 3-4:**
- ✅ Dashboard de contabilidad
- ✅ Reportes
- ✅ Tours guiados

**Día 5:**
- ✅ Pruebas de interfaz
- ✅ Optimización de assets
- ✅ Compatibilidad de navegadores

---

### Semana 5: Pruebas y Documentación

**Día 1-2:**
- ✅ Pruebas exhaustivas
- ✅ Corrección de bugs
- ✅ Optimización de rendimiento

**Día 3-4:**
- ✅ Documentación de usuario
- ✅ Documentación técnica
- ✅ Guías de instalación

**Día 5:**
- ✅ Revisión final
- ✅ Preparación para producción
- ✅ Entrega

---

## 🚀 PASOS DE IMPLEMENTACIÓN INMEDIATOS

### Paso 1: Crear Estructura Base (30 minutos)

```bash
# Crear carpeta del módulo
mkdir "c:\Program Files\Odoo 19.0.20251210\server\custom_addons\contabilidad"

# Crear subcarpetas
cd "c:\Program Files\Odoo 19.0.20251210\server\custom_addons\contabilidad"
mkdir models views wizard security data static tests doc
mkdir static\description static\src static\src\js static\src\xml static\src\scss
```

### Paso 2: Crear __manifest__.py (15 minutos)

```python
{
    'name': 'Contabilidad Avanzada',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Accounting',
    'sequence': 30,
    'summary': 'Facturación, Pagos, Reconciliación Bancaria y Seguimiento',
    'description': """
Módulo de Contabilidad Avanzada para Odoo 19 Community
======================================================
Funcionalidades:
- Gestión de años fiscales
- Reconciliación bancaria avanzada
- Modelos de reconciliación automática
- Bloqueo de fechas contables
- Dashboard de contabilidad
    """,
    'author': 'Tu Empresa',
    'website': 'https://tuempresa.com',
    'depends': ['account', 'mail', 'web'],
    'data': [
        # Seguridad
        'security/contabilidad_security.xml',
        'security/ir.model.access.csv',
        
        # Datos
        'data/ir_cron.xml',
        
        # Vistas
        'views/account_fiscal_year_views.xml',
        'views/bank_rec_widget_views.xml',
        'views/account_reconcile_model_views.xml',
        'views/contabilidad_menuitems.xml',
        
        # Wizards
        'wizard/account_change_lock_date_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'contabilidad/static/src/js/**/*.js',
            'contabilidad/static/src/xml/**/*.xml',
            'contabilidad/static/src/scss/**/*.scss',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

### Paso 3: Crear __init__.py (5 minutos)

```python
# -*- coding: utf-8 -*-

from . import models
from . import wizard
```

### Paso 4: Implementar Primer Modelo (1 hora)

Crear `models/account_fiscal_year.py` con toda la lógica necesaria.

---

## 📊 MÉTRICAS DE ÉXITO

### KPIs del Proyecto

1. **Cobertura de Funcionalidades:** >= 90%
2. **Cobertura de Pruebas:** >= 80%
3. **Bugs Críticos:** 0
4. **Bugs Menores:** < 5
5. **Rendimiento:** Tiempo de carga < 2 segundos
6. **Compatibilidad:** 100% con Odoo 19 Community

---

## 🔄 PROCESO DE DESARROLLO

### Metodología
- **Desarrollo Iterativo:** Modelo por modelo
- **Pruebas Continuas:** Después de cada implementación
- **Revisión de Código:** Antes de cada commit
- **Documentación Continua:** Durante el desarrollo

### Control de Versiones
- **Git:** Control de versiones
- **Branches:** feature/*, bugfix/*, release/*
- **Commits:** Mensajes descriptivos

---

## 📞 CONTACTO Y SOPORTE

### Durante el Desarrollo
- **Desarrollador:** Antigravity AI
- **Revisión:** Usuario
- **Pruebas:** Usuario + Equipo

### Post-Implementación
- **Soporte:** A definir
- **Mantenimiento:** A definir
- **Actualizaciones:** A definir

---

**Documento creado:** 2026-02-04
**Última actualización:** 2026-02-04
**Estado:** APROBADO PARA IMPLEMENTACIÓN
**Próximo paso:** Crear estructura base del módulo
