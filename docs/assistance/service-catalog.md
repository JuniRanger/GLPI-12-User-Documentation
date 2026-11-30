> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/service-catalog.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Catálogo de servicios

## Introducción

El Catálogo de servicios en GLPI 11.0 representa un rediseño importante de la interfaz de autoservicio, que ofrece a los usuarios finales una experiencia moderna e intuitiva para acceder a los servicios de TI. Esta nueva versión introduce un sistema avanzado de categorización, ilustraciones visuales y capacidades de búsqueda inteligente.

***

## Objetivos del Catálogo de servicios

* **Simplificar el acceso a los servicios**: Interfaz moderna e intuitiva;
* **Mejorar la experiencia del usuario**: Navegación basada en categorías con ilustraciones;
* **Facilitar la búsqueda**: Búsqueda difusa avanzada y filtros inteligentes;
* **Organizar los servicios**: Sistema jerárquico de categorías;
* **Personalizar visualización**: Ilustraciones y descripciones enriquecidas;

***

## Configuración del Catálogo de servicios

### Habilitación del Catálogo de servicios

{% stepper %}
{% step %}

### **Configuración global**

1. Inicie sesión con una cuenta de administrador;
2. Navegue a **`Administration` > `Entities`**;
3. Seleccione la entidad raíz o la entidad de destino;
4. Acceda a la pestaña **Inicio de la Mesa de ayuda**;

![Entity configuration page, Helpdesk home tab](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/AGRp3c0N2SmA2W3jBqI2/setup_heldesk_home.png)
{% endstep %}

{% step %}

### **Configuración del catálogo**

Las opciones de configuración disponibles son:

**Barra de búsqueda**:

* **Opciones**: Habilitado/Deshabilitado;
* **Para entidades hijas**: opción adicional "**Heredado de la entidad padre**";

**Catálogo de servicios**:

* **Opciones**: Habilitado/Deshabilitado
* **Para entidades hijas**: opción adicional "**Heredado de la entidad padre**"

**Expandir categorías en el catálogo de servicios**:

* **Opciones**: Habilitado/Deshabilitado
* **Para entidades hijas**: opción adicional "**Heredado de la entidad padre**"

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/RI2jvdU3A5O7v3mU1cGW/general_setup_heldpdesk_home.png" alt=""><figcaption><p>Opciones de configuración del catálogo de servicios (Parte inferior de <strong><code>Administration</code></strong> > <strong><code>Entities</code></strong> > pestaña Inicio de mesa de ayuda)</p></figcaption></figure>
{% endstep %}

{% step %}

### **Guardar configuración**

Haga clic en el botón **"Save general settings"** para aplicar los cambios.
{% endstep %}
{% endstepper %}

***

## Gestión de Categorías

### Creación de Categorías

{% stepper %}
{% step %}

### **Acceso a la Gestión de Categorías**

1. Navegue a **`Administration` > `Forms` > `Service catalog categories`**

   <div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ugzwdEHQ1V01h5WANTdL/view_category_service_catalog.png" alt="Service catalog categories button"></div>
2. Haga clic en **Agregar** para crear una nueva categoría

   ![Form categories list](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/okSRuPz0Ji0vWKltCDBy/add_category_service_catalog.png)
   {% endstep %}

{% step %}

### **Configuración de categoría**

| Campo            | Descripción                   | Requerido |
| ---------------- | ----------------------------- | -------- |
| **Nombre**         | Nombre mostrado en el catálogo | ✅ Sí     |
| **Descripción**  | Descripción enriquecida (HTML)       | ❌ No     |
| **Ilustración** | Imagen representativa          | ❌ No     |
| **Categoría**     | Jerarquía superior (opcional)   | ❌ No     |

![Category creation form](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/OZRYJJcUFilaCU2XRfM2/general_view_category.png)
{% endstep %}

{% step %}

### **Configuración visual**

**Ilustración**:

* Formatos admitidos: PNG, JPG;
* Tamaño recomendado: 400x300px;
* Ilustración predeterminada si no se especifica;

**Descripción enriquecida**:

* Soporte HTML limitado (sin imágenes)
  {% endstep %}
  {% endstepper %}

***

## Organización jerárquica

### **Estructura recomendada**:

```
📁 IT Services
├── 📁 Hardware
│   ├── 📋 Computer request
│   └── 📋 Accessory request
├── 📁 Software
│   ├── 📋 Software installation
│   └── 📋 Software license
└── 📁 Support
    ├── 📋 Technical assistance
    └── 📋 Training
```

{% hint style="success" icon="lightbulb-on" %}
**Mejores prácticas**:

* Máximo 3 niveles de profundidad
* Nombres cortos y explícitos
* Ilustraciones consistentes por tema
* Descripciones claras y concisas
  {% endhint %}

***

## Configuración de formularios

### Agregar un formulario al catálogo

{% stepper %}
{% step %}

### **Creación/Edición de formularios**

1. Navegue a **`Administration` > `Forms`**
2. Cree un nuevo formulario o edite uno existente
3. Acceda a la pestaña **Catálogo de servicios**

   <div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/3Q23MDb3l5bE93VK0U0j/adding_form_catalog.png" alt="Form Service catalog tab"></div>

{% endstep %}

{% step %}

### **Configuración del catálogo**

**Información del catálogo**:

| Campo            | Descripción           | Uso                             |
| ---------------- | --------------------- | ------------------------------- |
| **Descripción**  | Descripción HTML enriquecida | Se muestra en la tarjeta de servicio       |
| **Ilustración** | Imagen de servicio         | Imagen de tarjeta (400x300px)         |
| ZXQ00013QxZCategoría**     | Categoría asociada   | Organización jerárquica       |
| **Fijar arriba**   | Servicio prioritario      | Se muestra primero, no filtrable |

![Catalog metadata configuration](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/w74KR3hZqyfwaZHCxynC/setup_option_form.png)
{% endstep %}

{% step %}

### **Metadatos avanzados**

**Descripción optimizada**:

* Usar editor enriquecido para formato
* Evitar imágenes (no compatibles)
* Mantener conciso (3-4 líneas máx.)
* Incluir palabras clave para búsqueda

**Ilustración personalizada**:

* Selector de ilustración integrado
* Biblioteca de iconos predeterminada
* Carga de imagen personalizada

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/tSre7VRsU4u3po8R0mnY/add_custom_image.png" alt=""><figcaption><p>Sube tu ilustración</p></figcaption></figure>
{% endstep %}
{% endstepper %}

***

## Gestión de derechos de acceso

### **Control de acceso a formularios**:

* Utiliza el sistema de control de acceso de GLPI
* Verifica los derechos del usuario conectado
* Filtra automáticamente los formularios inaccesibles
* Es compatible con Entidades y recursividad

### **Configuración de derechos**:

1. Acceda a la pestaña **Control de acceso** del formulario
2. Defina los criterios de acceso (perfiles, Entidades, etc.)
3. Pruebe con diferentes cuentas de usuario

   <div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/9M0rPorke11RUllr1PYk/access_control_form.png" alt="Access control tab"></div>

***

## Experiencia del usuario

### Navegación por el catálogo

#### **Acceso al catálogo**

1. Inicie sesión en la interfaz de usuario de GLPI
2. Navegue directamente a `/ServiceCatalog` o acceda a través del botón `+ Create a ticket`

![Access to the Service catalog](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/3yOjg5K4WgkmnSrfiylg/create_ticket_by_catalog.png)

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/pg1WHVo0JWqsZgo7mwrm/view_all_categories_catalog.png" alt=""><figcaption><p>Página de inicio del catálogo de servicios</p></figcaption></figure>

***

## Funciones de búsqueda

### **Barra de búsqueda**

* **Búsqueda difusa**: Tolerancia a errores de tipeo
* **Búsqueda en tiempo real**: Filtrado instantáneo
* **Campos de búsqueda**: Nombre y descripción del servicio
* **Servicios fijados**: Siempre visibles, no filtrados

### **Ejemplos de búsqueda**

* `computr` → encuentra "Solicitud de computadora"
* `install` → encuentra "Instalación de software"
* `hardware` → encuentra todos los servicios en la categoría "Hardware"

### Opciones de ordenamiento

#### **Estrategias disponibles**

| Icono | Estrategia           | Descripción       |
| ---- | -------------------- | --------------- |
| 🔤   | Alfabética         | A → Z por nombre  |
| 🔤↓  | Alfabética inversa Z → A por nombre  |
| ⭐    | Popularidad          | Más usados primero|

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ne1s9WBbSRNVMXjNF7jY/sort_by.png" alt="Sort options dropdown"></div>

#### **Ordenamiento por popularidad**

* Basado en el recuento de uso;
* Destaca los servicios populares;
* Útil para identificar necesidades recurrentes;

***

## Características avanzadas

### Integración con la base de conocimiento

#### **Visualización automática**

* Artículos de la base de conocimiento integrados en el catálogo
* Filtrado de derechos de acceso de usuario
* Búsqueda unificada (formularios + artículos)

#### **Configuración**

1. Edite la base de conocimiento correspondiente;
2. Haz clic en el menú derecho <i class="fa-ellipsis-vertical">:ellipsis-vertical:</i>;
3. Pestaña **Service catalog**;
4. Selecciona el botón de activación <i class="fa-toggle-large-on">:toggle-large-on:</i> para la opción **Show in service catalog**;

   <div align="left"><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-cc0c608301fa4d983f46d39bb08169e301143cf7%2Fassistance-show-KB.png?alt=media" alt="Service catalog form for KB"></div>

***

## Servicios fijados

### **Característica**

* Servicios prioritarios siempre visibles;
* No afectados por filtros de búsqueda;
* Posicionados primero en la visualización;

### **Configuración**

1. Edite el formulario correspondiente;
2. Pestaña **Catálogo de servicios**;
3. Marque la opción **Fijar en la parte superior del catálogo de servicios**;

   <div align="left"><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-89304de762bfebd42347e45c2524b813c8182f8b%2Fassistance-pin-KB.png?alt=media" alt="Pin to top configuration"></div>

***

## Administración y permisos

### Permisos requeridos

#### **Administrador**

* **Entidades**: Configuración del catálogo de servicios por entidad;
* **Forms**: Creación y gestión de formularios;
* **Categories**: Gestión de jerarquía de categorías;

#### **Service Manager**

* **Forms**: Modificación de metadatos del catálogo de servicios;
* **Categories**: Creación dentro del ámbito de la entidad;

#### **End User**

* **Assistance**: Acceso de solo lectura al catálogo de servicios;
* **Forms**: Envío de formularios según los derechos de acceso.

\ <br>


---