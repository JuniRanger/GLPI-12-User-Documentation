[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/helpdesk-translation.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Traducción del servicio de asistencia
## **Presentación de la funcionalidad**

El **"Traducciones para el servicio de atención al cliente"** Esta función es una nueva incorporación importante en GLPI 11 que permite traducir todos los elementos personalizables de la interfaz del servicio de atención al cliente a diferentes idiomas. Esta función es especialmente útil para organizaciones multinacionales con usuarios que hablan varios idiomas.

## **Elementos traducibles**

Esta función permite la traducción de:

1. **Pestañas de la mesa de ayuda**:
   * Títulos de mosaicos personalizados
   * Descripción de los azulejos
   * Contenido de texto enriquecido de baldosas
2. **Configuración de la entidad**:
   * Títulos personalizados para la página de inicio del servicio de atención al cliente
   * Mensajes de bienvenida personalizados
   * Otros textos configurables por entidad
3. **Formularios integrados**:
   * Títulos y descripciones de formularios vinculados a los elementos

## **Acceder a la función**

### **Requisitos**

* Permisos de administración en GLPI
* Acceso a **Configuración** menú
* Al menos un idioma alternativo configurado en GLPI

### **Navegación**

1. Inicie sesión en GLPI como administrador
2. Navegue a **Configuración** menú
3. Haga clic en **General**
4. Seleccione **"Traducciones para el servicio de atención al cliente"** tab

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/xi9bciyd9UtFDJ8DO0jA/helpdesk-translation.png" alt="" width="563"><figcaption><p>Acceso a las traducciones, Soporte técnico</p></figcaption></figure></div>

## **Interfaz de gestión de traducción**

### **Resumen**

La interfaz de traducción del servicio de soporte técnico se presenta como una tabla que enumera:

* **Idioma**: El idioma de traducción con su nombre completo
* **Traducido**: Porcentaje de traducción completado (barra de progreso)
* **Traducciones a realizar**Número de elementos sin traducir
* **Traducciones obsoletas**Número de traducciones a revisar

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/2eWhusBv21tIfAT0k80U/view_translation.png" alt=""><figcaption><p>Interfaz principal</p></figcaption></figure>

### **Agregar un idioma**

El **"Añadir idioma"** El botón en la parte superior de la interfaz le permite iniciar la traducción para un nuevo idioma.

### **Procedimiento para agregar un nuevo idioma**

### **Selección de idioma**

1. Haga clic en **"Añadir idioma"** botón
2. Se abre una ventana emergente con una lista desplegable
3. Seleccione el idioma deseado de la lista
4. Haga clic **"Añadir"**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/4rWy4dKSHTChUvTyEboG/add_translation.png" alt=""><figcaption><p>Método de adición de idioma</p></figcaption></figure>

!!! info
    Solo los idiomas que aún no están configurados para la traducción aparecen en la lista.

### **Crear las primeras traducciones**

Una vez que se haya añadido el idioma:

* GLPI crea automáticamente registros de traducción vacíos
* El lenguaje aparece en la tabla principal.
* El estado indica que el 0% de la traducción ha sido completado.
* Todas las traducciones están marcadas como "por hacer"

### **Traducir elementos**

#### **Acceder a la interfaz de traducción**

1. En la tabla principal, haga clic en el **Nombre del idioma** desea editar
2. Se abre una ventana modal con la interfaz de traducción detallada

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/i97XUHrJ5VkOox9NyAVU/translation_elements.png" alt=""><figcaption><p>Interfaz de traducción detallada</p></figcaption></figure>

#### **Estructura de la interfaz de traducción**

La interfaz de traducción está organizada en una tabla con tres columnas:

1. **Tipo/Nombre**Descripción del elemento a traducir
2. **Predeterminado (\[idioma predeterminado])**: Valor original en el idioma predeterminado de GLPI
3. **\[Idioma de destino]**: Campo de entrada para la traducción

**Categorías de elementos traducibles**

Los elementos se agrupan por categorías:

**Entidades**

* **Título personalizado de la página de inicio**Título que se muestra en la parte superior de la página del servicio de atención al cliente
* **Mensaje de bienvenida**: Texto de bienvenida personalizado (texto enriquecido)

**Pestañas de la mesa de ayuda**

Para cada tile configurado:

* **Título**Título que se muestra en el elemento
* **Descripción**Descripción que se muestra debajo del título (se pueden utilizar formatos de texto enriquecido)

**Otros elementos**

Dependiendo de la configuración, pueden aparecer otros elementos (formularios, etc.)

#### **Introduciendo traducciones**

**Campos de texto sencillos**

1. Haga clic en el campo de traducción al idioma de destino.
2. Introduzca su traducción.
3. El texto se guarda automáticamente al enviarlo.

**Campos de texto enriquecido (con editor)**

1. Los campos con un editor de texto enriquecido permiten la aplicación de formato.
2. Utilice las herramientas del editor para formatear el texto
3. Puede incluir enlaces, texto en negrita, cursiva, etc.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/sAlUYI2CRqvtv41WDwgC/rich_text.png" alt=""><figcaption><p>Ejemplo de convulsiones</p></figcaption></figure>

#### **Ejemplo de resultado**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/vxgx9jczztoqzxDzHt1K/example.png" alt=""><figcaption><p>Las fichas han sido traducidas en el sistema de ayuda</p></figcaption></figure>

#### **Indicadores visuales**

**Traducciones obsoletas**

* Un icono ⚠️ amarillo aparece junto a los campos cuyo valor predeterminado ha cambiado desde la última traducción.
* Una подсказка indica: "El valor predeterminado ha cambiado desde la última traducción"
* Estas traducciones deben ser revisadas.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/9lQGQioXmWUIVgVER0ZZ/obsolete_translation.png" alt=""><figcaption><p>Traducción obsoleta</p></figcaption></figure>

### **Eliminar un idioma de traducción**

### **Procedimiento de eliminación**

1. Abrir la interfaz de traducción para el idioma que se va a eliminar
2. Haga clic en **"Eliminar"** botón (icono de cubo de basura)
3. Todas las traducciones para este idioma serán eliminadas permanentemente

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/tKxxXjvbqsOEPjvaQdgm/delete_translation.png" alt=""><figcaption><p>Botón de eliminación</p></figcaption></figure>

!!! danger
    Esta acción es irreversible. Todas las traducciones para el idioma se perderán.


---