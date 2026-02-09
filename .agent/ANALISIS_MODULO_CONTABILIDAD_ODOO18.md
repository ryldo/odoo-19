# ANÁLISIS DETALLADO: MÓDULO ACCOUNT_ACCOUNTANT - ODOO 18 ENTERPRISE

## 📋 INFORMACIÓN GENERAL

**Ubicación:** `C:\Users\USUARIO\Documents\meditech\med18\root\odoo\med18\addons\account_accountant`

**Nombre del Módulo:** Invoicing (account_accountant)
**Versión:** 1.1
**Categoría:** Accounting/Accounting
**Licencia:** OEEL-1 (Odoo Enterprise Edition License)
**Descripción:** Módulo Enterprise que proporciona funcionalidades avanzadas de facturación, pagos, seguimiento y sincronización bancaria.

---

## 🎯 DEPENDENCIAS

```python
'depends': ['account', 'mail_enterprise', 'web_tour']
```

**Análisis de dependencias:**
- `account`: Módulo base de contabilidad (Community)
- `mail_enterprise`: Funcionalidades empresariales de correo (Enterprise)
- `web_tour`: Tours guiados para la interfaz web

**⚠️ IMPORTANTE:** Para Odoo 19 Community, necesitaremos reemplazar `mail_enterprise` con `mail` (versión Community).

---

## 📊 ESTRUCTURA DE MODELOS Y TABLAS

### 1. **account.fiscal.year** (NUEVA TABLA)
**Archivo:** `models/account_fiscal_year.py`
**Tabla PostgreSQL:** `account_fiscal_year`

**Campos:**
- `name` (Char): Nombre del año fiscal
- `date_from` (Date): Fecha de inicio
- `date_to` (Date): Fecha de fin
- `company_id` (Many2one → res.company): Compañía

**Restricciones:**
- No puede haber solapamiento entre años fiscales
- La fecha de fin debe ser posterior a la fecha de inicio
- No se pueden crear años fiscales en compañías hijas

---

### 2. **bank.rec.widget** (MODELO TRANSIENT - NO CREA TABLA)
**Archivo:** `models/bank_rec_widget.py`
**Tabla PostgreSQL:** NO CREA TABLA (`_auto = False`, `_table_query = "0"`)

**Descripción:** Widget de reconciliación bancaria para una sola línea de extracto bancario.

**Campos principales:**
- `st_line_id` (Many2one → account.bank.statement.line)
- `move_id` (Many2one → account.move)
- `partner_id` (Many2one → res.partner)
- `line_ids` (One2many → bank.rec.widget.line)
- `available_reco_model_ids` (Many2many → account.reconcile.model)
- `state` (Selection): invalid, valid, reconciled
- `transaction_currency_id` (Many2one → res.currency)
- `journal_currency_id` (Many2one → res.currency)

**Funcionalidades clave:**
- Reconciliación automática de líneas bancarias
- Aplicación de modelos de reconciliación
- Gestión de diferencias de cambio
- Descuentos por pronto pago
- Reconciliación parcial

---

### 3. **bank.rec.widget.line** (MODELO TRANSIENT - NO CREA TABLA)
**Archivo:** `models/bank_rec_widget_line.py`
**Tabla PostgreSQL:** NO CREA TABLA

**Descripción:** Líneas del widget de reconciliación bancaria.

**Campos principales:**
- `wizard_id` (Many2one → bank.rec.widget)
- `flag` (Selection): liquidity, auto_balance, manual, aml, new_aml, tax_line, early_payment, exchange_diff
- `source_aml_id` (Many2one → account.move.line)
- `account_id` (Many2one → account.account)
- `partner_id` (Many2one → res.partner)
- `currency_id` (Many2one → res.currency)
- `amount_currency` (Monetary)
- `balance` (Monetary)
- `tax_ids` (Many2many → account.tax)
- `reconcile_model_id` (Many2one → account.reconcile.model)

---

### 4. **account.reconcile.model** (EXTENSIÓN)
**Archivo:** `models/account_reconcile_model.py`
**Tabla PostgreSQL:** `account_reconcile_model` (ya existe en account base)

**Métodos añadidos:**
- `_apply_lines_for_bank_widget()`: Aplica líneas del modelo al widget bancario
- `_apply_rules()`: Aplica reglas de reconciliación
- `_is_applicable_for()`: Verifica si el modelo es aplicable
- `_get_invoice_matching_amls_candidates()`: Obtiene candidatos para matching de facturas
- `_get_invoice_matching_st_line_tokens()`: Extrae tokens de la línea de extracto
- `_check_rule_propositions()`: Verifica restricciones de las proposiciones

**Lógica de matching:**
1. **Matching por tokens numéricos:** Extrae números de referencias y nombres
2. **Matching por tokens exactos:** Coincidencias exactas de texto
3. **Matching por monto:** Coincidencia exacta de montos
4. **Matching por partner:** Filtrado por socio comercial

---

### 5. **account.reconcile.model.line** (EXTENSIÓN)
**Archivo:** `models/account_reconcile_model_line.py`
**Tabla PostgreSQL:** `account_reconcile_model_line` (ya existe en account base)

**Métodos añadidos:**
- `_prepare_aml_vals()`: Prepara valores para crear líneas de asiento
- `_apply_in_manual_widget()`: Aplica en widget manual
- `_apply_in_bank_widget()`: Aplica en widget bancario

**Tipos de monto:**
- `percentage_st_line`: Porcentaje de la línea de extracto
- `regex`: Extracción por expresión regular
- `percentage`: Porcentaje del residual
- `fixed`: Monto fijo

---

### 6. **account.move** (EXTENSIÓN)
**Archivo:** `models/account_move.py`
**Tabla PostgreSQL:** `account_move` (ya existe en account base)

**Campos añadidos:**
- Campos relacionados con reconciliación bancaria
- Campos de estado de reconciliación
- Campos de descuento por pronto pago

**Métodos añadidos:**
- Métodos de reconciliación avanzada
- Métodos de gestión de descuentos
- Métodos de validación de asientos

---

### 7. **account.bank.statement** (EXTENSIÓN)
**Archivo:** `models/account_bank_statement.py`
**Tabla PostgreSQL:** `account_bank_statement` (ya existe en account base)

**Funcionalidades añadidas:**
- Reconciliación automática de extractos
- Gestión de líneas de extracto
- Integración con widget de reconciliación

---

### 8. **account.payment** (EXTENSIÓN)
**Archivo:** `models/account_payment.py`
**Tabla PostgreSQL:** `account_payment` (ya existe en account base)

**Funcionalidades añadidas:**
- Mejoras en el proceso de pago
- Integración con reconciliación bancaria

---

### 9. **res.company** (EXTENSIÓN)
**Archivo:** `models/res_company.py`
**Tabla PostgreSQL:** `res_company` (ya existe en base)

**Campos añadidos:**
- Configuraciones de reconciliación bancaria
- Configuraciones de año fiscal
- Configuraciones de bloqueo de fechas

---

### 10. **res.config.settings** (EXTENSIÓN)
**Archivo:** `models/res_config_settings.py`
**Tabla PostgreSQL:** `res_config_settings` (transitorio)

**Configuraciones añadidas:**
- Configuración de reconciliación automática
- Configuración de modelos de reconciliación
- Configuración de años fiscales

---

## 🔐 SEGURIDAD Y PERMISOS

### Grupos de seguridad:
1. **account.group_account_basic** → "Invoicing & Banks"
2. **account.group_account_manager** → "Administrator" (incluye group_account_basic)
3. **account_accountant.group_fiscal_year** → "Allow to define fiscal years"

### Permisos de acceso (ir.model.access.csv):

| Modelo | Grupo | Leer | Escribir | Crear | Eliminar |
|--------|-------|------|----------|-------|----------|
| account.fiscal.year | account_readonly | ✓ | ✗ | ✗ | ✗ |
| account.fiscal.year | account_manager | ✓ | ✓ | ✓ | ✓ |
| bank.rec.widget | account_user | ✓ | ✓ | ✓ | ✓ |
| bank.rec.widget.line | account_user | ✓ | ✓ | ✓ | ✓ |
| account.change.lock.date | account_manager | ✓ | ✓ | ✓ | ✗ |
| account.auto.reconcile.wizard | account_user | ✓ | ✓ | ✓ | ✗ |
| account.reconcile.wizard | account_user | ✓ | ✓ | ✓ | ✗ |

---

## 📁 VISTAS XML

### Vistas principales:
1. **account_fiscal_year_view.xml** - Gestión de años fiscales
2. **bank_rec_widget_views.xml** - Widget de reconciliación bancaria (27KB - muy complejo)
3. **account_reconcile_views.xml** - Vistas de reconciliación
4. **account_reconcile_model_views.xml** - Modelos de reconciliación
5. **account_move_views.xml** - Extensiones de asientos contables
6. **account_journal_dashboard_views.xml** - Dashboard de diarios
7. **account_payment_views.xml** - Vistas de pagos
8. **res_config_settings_views.xml** - Configuraciones

---

## 🧙 WIZARDS

### 1. **account.change.lock.date**
**Archivo:** `wizard/account_change_lock_date.py`
**Función:** Cambiar fechas de bloqueo contable

### 2. **account.auto.reconcile.wizard**
**Archivo:** `wizard/account_auto_reconcile_wizard.py`
**Función:** Reconciliación automática masiva

### 3. **account.reconcile.wizard**
**Archivo:** `wizard/account_reconcile_wizard.py`
**Función:** Wizard de reconciliación manual

---

## 📦 DATOS INICIALES

### Archivos de datos:
1. **data/ir_cron.xml** - Tareas programadas (cron jobs)
2. **data/digest_data.xml** - Datos de resumen/digest
3. **data/account_accountant_tour.xml** - Tours guiados

---

## 🎨 ASSETS (JavaScript/CSS)

### JavaScript:
- `static/src/js/tours/account_accountant.js` - Tours
- `static/src/components/**/*` - Componentes web

### XML Templates:
- `static/src/**/*.xml` - Templates de componentes

### Tests:
- `static/tests/**/*` - Tests unitarios
- `static/tests/tours/**/*` - Tests de tours

---

## 🔧 HOOKS

### Post-install hook: `_account_accountant_post_init`
**Función:**
1. Instala módulos SEPA si la compañía está en zona SEPA
2. Carga datos de plantilla de cuentas para cada compañía

### Uninstall hook: `uninstall_hook`
**Función:**
1. Deshabilita el grupo básico de contabilidad
2. Limpia usuarios del grupo
3. Ajusta categorías de grupos

---

## 📊 TABLAS NUEVAS CREADAS

### Resumen de tablas PostgreSQL que se crean:

1. **account_fiscal_year** ✓ (Nueva tabla)
   - id
   - name
   - date_from
   - date_to
   - company_id
   - create_uid
   - create_date
   - write_uid
   - write_date

2. **bank_rec_widget** ✗ (NO se crea - modelo transient)

3. **bank_rec_widget_line** ✗ (NO se crea - modelo transient)

4. **account_change_lock_date** ✓ (Wizard - tabla temporal)

5. **account_auto_reconcile_wizard** ✓ (Wizard - tabla temporal)

6. **account_reconcile_wizard** ✓ (Wizard - tabla temporal)

---

## 🎯 FUNCIONALIDADES CLAVE

### 1. **Reconciliación Bancaria Avanzada**
- Widget interactivo de reconciliación
- Matching automático inteligente
- Sugerencias basadas en IA/reglas
- Gestión de diferencias de cambio
- Reconciliación parcial

### 2. **Años Fiscales**
- Definición de períodos fiscales personalizados
- Validación de solapamientos
- Gestión por compañía

### 3. **Modelos de Reconciliación**
- Reglas de matching por:
  - Monto
  - Partner
  - Texto/referencia
  - Expresiones regulares
- Aplicación automática de write-offs
- Tolerancia de pago

### 4. **Descuentos por Pronto Pago**
- Detección automática
- Aplicación en reconciliación
- Cálculo de diferencias

### 5. **Bloqueo de Fechas**
- Bloqueo de períodos contables
- Wizard de cambio de fechas
- Validaciones de seguridad

---

## 🚀 PLAN DE MIGRACIÓN A ODOO 19 COMMUNITY

### Desafíos identificados:

1. **Dependencia de mail_enterprise**
   - Solución: Reemplazar con `mail` (Community)

2. **Licencia OEEL-1**
   - Solución: Cambiar a LGPL-3 o AGPL-3

3. **Modelos transient complejos**
   - Solución: Mantener la misma arquitectura (compatible con Community)

4. **Assets web complejos**
   - Solución: Verificar compatibilidad con Odoo 19

5. **Hooks de instalación**
   - Solución: Adaptar para Odoo 19

### Pasos recomendados:

1. ✅ Crear estructura base del módulo
2. ✅ Migrar modelos Python
3. ✅ Adaptar vistas XML
4. ✅ Migrar wizards
5. ✅ Adaptar seguridad
6. ✅ Migrar assets JavaScript
7. ✅ Probar funcionalidades
8. ✅ Ajustar hooks
9. ✅ Documentar cambios

---

## 📝 NOTAS IMPORTANTES

1. **El módulo NO crea muchas tablas nuevas**, principalmente extiende modelos existentes del módulo `account` base.

2. **Los modelos más complejos son transient** (bank.rec.widget y bank.rec.widget.line), lo que significa que no persisten en la base de datos.

3. **La única tabla nueva permanente es `account_fiscal_year`**.

4. **La mayor parte de la funcionalidad está en la lógica Python** y en los componentes JavaScript del widget de reconciliación.

5. **El módulo es altamente dependiente de la versión Enterprise** de Odoo, pero la mayoría de funcionalidades pueden ser replicadas en Community.

---

## 🔍 PRÓXIMOS PASOS

1. Analizar el módulo `account_statement_reports` (complementario)
2. Crear estructura del nuevo módulo para Odoo 19 Community
3. Migrar modelo por modelo
4. Probar cada funcionalidad
5. Documentar diferencias y limitaciones

---

**Fecha de análisis:** 2026-02-04
**Analista:** Antigravity AI
**Versión de Odoo analizada:** 18.0 Enterprise
**Versión de Odoo destino:** 19.0 Community
