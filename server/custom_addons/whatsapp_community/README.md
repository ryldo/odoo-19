# WhatsApp Community - Odoo 19

## 📱 Descripción

Módulo de integración de WhatsApp Business para Odoo 19 Community Edition. Este módulo permite enviar y recibir mensajes de WhatsApp directamente desde Odoo utilizando la API oficial de Meta Graph, sin necesidad de servicios IAP de terceros.

## ✨ Características Principales

### 🎯 Funcionalidades Core
- ✅ **Integración Directa con Meta Graph API** - Sin intermediarios IAP
- ✅ **Envío de Mensajes** - Plantillas y mensajes de texto libre
- ✅ **Recepción de Mensajes** - Webhook para mensajes entrantes
- ✅ **Dashboard Interactivo** - Estadísticas en tiempo real
- ✅ **Integración con Chatter** - Botón de WhatsApp en todos los registros
- ✅ **Múltiples Cuentas** - Soporte para varias cuentas de WhatsApp Business

### 📊 Dashboard de Estadísticas
El módulo incluye un dashboard moderno y responsive que muestra:
- Total de mensajes enviados
- Tasa de éxito de entrega
- Mensajes leídos y tasa de lectura
- Mensajes fallidos con detalles de error
- Mensajes pendientes
- Mensajes entrantes

### 🎨 Vistas Mejoradas
- **Vista de Lista** - Con filtros avanzados y panel de búsqueda
- **Vista Kanban** - Para visualización móvil optimizada
- **Vista de Formulario** - Con información detallada del mensaje
- **Configuración de Cuenta** - Con guía de setup integrada

## 🚀 Instalación

### Requisitos Previos
1. Odoo 19 Community Edition
2. Cuenta de Meta Business
3. WhatsApp Business API configurada
4. Python 3.10+
5. Librería `requests` instalada

### Pasos de Instalación

1. **Clonar el módulo**
```bash
cd /path/to/odoo/addons
git clone [repository-url] whatsapp_community
```

2. **Actualizar lista de módulos**
```bash
# Reiniciar Odoo con actualización
./odoo-bin -u whatsapp_community -d your_database
```

3. **Instalar desde la interfaz**
- Ir a Aplicaciones
- Buscar "WhatsApp Community"
- Hacer clic en "Instalar"

## ⚙️ Configuración

### 1. Configurar Meta Business App

1. Crear una aplicación en [Meta for Developers](https://developers.facebook.com)
2. Agregar el producto WhatsApp
3. Obtener las credenciales:
   - App ID
   - App Secret
   - WhatsApp Business Account ID
   - Phone Number ID
   - Access Token (permanente recomendado)

### 2. Configurar en Odoo

1. Ir a **WhatsApp > Configuración > Cuentas**
2. Crear una nueva cuenta
3. Completar los campos:
   - **Nombre**: Nombre descriptivo (ej: "Ventas WhatsApp")
   - **App ID**: Tu Meta App ID
   - **App Secret**: Tu App Secret
   - **Account ID**: WhatsApp Business Account ID
   - **Phone Number ID**: ID del número de teléfono
   - **Access Token**: Token de acceso permanente
   - **Webhook Verify Token**: Token personalizado para webhook

4. Hacer clic en **"Test Connection"** para verificar

### 3. Configurar Webhook

1. En tu aplicación de Meta, configurar el webhook:
   - **URL**: `https://tu-dominio-odoo.com/whatsapp/webhook`
   - **Verify Token**: El mismo que configuraste en Odoo
   - **Campos a suscribir**: `messages`

2. Verificar que el webhook esté activo

## 📖 Uso

### Enviar Mensajes desde el Chatter

1. Abrir cualquier registro con campo de teléfono (contacto, cliente, etc.)
2. Hacer clic en el botón **WhatsApp** en el chatter
3. Seleccionar plantilla o escribir mensaje libre
4. Enviar

### Usar Plantillas

1. Ir a **WhatsApp > Plantillas**
2. Crear plantilla con variables dinámicas
3. Las plantillas deben estar aprobadas por Meta primero
4. Usar la plantilla al enviar mensajes

### Monitorear Mensajes

1. Ir a **WhatsApp > Mensajes**
2. Ver dashboard con estadísticas
3. Filtrar por estado, fecha, cuenta, etc.
4. Ver detalles de mensajes fallidos

## 🔧 Arquitectura Técnica

### Modelos Principales

#### `whatsapp.account`
Gestiona las cuentas de WhatsApp Business conectadas.

#### `whatsapp.message`
Almacena todos los mensajes enviados y recibidos con su estado.

#### `whatsapp.template`
Gestiona las plantillas de mensajes aprobadas por Meta.

#### `whatsapp.composer`
Wizard para componer y enviar mensajes.

### Componentes JavaScript

#### `WhatsAppMessageDashboard`
Componente OWL que muestra estadísticas en tiempo real.

#### `ChatterPatch`
Extiende el chatter de Odoo para agregar el botón de WhatsApp.

### Estados de Mensaje

- `outgoing`: Mensaje creado, pendiente de envío
- `sent`: Enviado exitosamente a Meta
- `delivered`: Entregado al dispositivo del destinatario
- `read`: Leído por el destinatario
- `error`: Error en el envío
- `inbound`: Mensaje recibido

## 🎨 Personalización

### Agregar Campos Personalizados

```python
from odoo import models, fields

class WhatsAppMessageCustom(models.Model):
    _inherit = 'whatsapp.message'
    
    custom_field = fields.Char("Custom Field")
```

### Extender el Dashboard

```javascript
/** @odoo-module **/
import { WhatsAppMessageDashboard } from "@whatsapp_community/dashboard/whatsapp_dashboard";
import { patch } from "@web/core/utils/patch";

patch(WhatsAppMessageDashboard.prototype, {
    async loadStats() {
        await super.loadStats();
        // Agregar estadísticas personalizadas
    }
});
```

## 🔒 Seguridad

### Grupos de Seguridad

- `group_whatsapp_community_user`: Usuario básico (ver mensajes)
- `group_whatsapp_community_admin`: Administrador (configurar cuentas)

### Permisos

Los campos sensibles (tokens, secrets) solo son visibles para administradores.

## 🐛 Solución de Problemas

### Mensajes no se envían

1. Verificar configuración de cuenta
2. Usar "Test Connection" para validar credenciales
3. Revisar logs de Odoo: `grep WhatsApp /var/log/odoo/odoo.log`
4. Verificar que el token no haya expirado

### Webhook no recibe mensajes

1. Verificar que la URL sea accesible públicamente
2. Verificar que el verify token coincida
3. Revisar logs del webhook en Meta Developer Console
4. Asegurar que el servidor tenga HTTPS válido

### Dashboard no muestra estadísticas

1. Limpiar caché del navegador
2. Actualizar assets: `./odoo-bin -u whatsapp_community -d database`
3. Verificar consola del navegador para errores JavaScript

## 📝 Changelog

### Version 1.0.0 (2026-02-05)
- ✨ Lanzamiento inicial
- ✅ Dashboard interactivo con estadísticas
- ✅ Vistas mejoradas (List, Kanban, Form)
- ✅ Integración con Chatter
- ✅ Soporte para plantillas
- ✅ Test de conexión
- ✅ Guía de configuración integrada

## 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el repositorio
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📄 Licencia

LGPL-3 - Ver archivo LICENSE para más detalles

## 👥 Autores

- **Antigravity / Meditech** - Desarrollo inicial

## 🙏 Agradecimientos

- Comunidad de Odoo
- Meta WhatsApp Business API Documentation
- Contribuidores del proyecto

## 📞 Soporte

Para soporte técnico:
- 📧 Email: support@meditech.com.pe
- 🌐 Web: https://www.meditech.com.pe
- 📚 Documentación: [Link a docs]

---

**Nota**: Este módulo es para Odoo Community Edition y no requiere licencia Enterprise.
