Para el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en formato Markdown de las páginas de documentación están disponibles agregando `.md` a los URLs de página; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/external_links.md). Los agentes también pueden buscar y leer esta documentación a través de su servidor [MCP](https://help.glpi-project.org/~gitbook/mcp).

# Enlaces externos

Algunos elementos de GLPI se pueden asociar con un conjunto de enlaces a aplicaciones externas. Estos son visibles desde la pestaña **[Links**].

***

## Agregar un enlace externo

Haz clic en **+ Agregar**
Introduce un **nombre**
Introduce una **URL**
Elige tu **icono**
Puedes elegir abrirlo en una **página diferente**

![Add external link](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/IBDdOjYspqF6fI1HSFls/external_link_add.png)

Desde un objeto de GLPI, selecciona el enlace recién creado para que aparezca en la pestaña de Enlaces.

![View external link](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/OPQrEdHnKvCovqIEucLL/external_link_view.png)

***

## Agrega un "generico" enlace externo

Puedes agregar un enlace genérico para todos los elementos de un objeto de GLPI.

* En la **página de enlaces** de tu objeto, haz clic en **Configurar XXXXXXXX enlaces** (o ve a **Setup** > **Enlaces externos**)
* Haz clic en **+ Agregar**

Para configurar un enlace, es posible utilizar etiquetas que se reemplazarán por los valores del elemento. Los enlaces externos utilizan ahora plantillas Twig. Los enlaces existentes serán convertidos automáticamente durante la actualización a GLPI 11, pero los enlaces nuevos necesitan utilizar sintaxis Twig. \[NAME] -> {{ NAME }}.

Las etiquetas son :

| {{LOGIN}}       | El nombre de usuario del usuario conectado                                                                                                                                                                                                                                                                                          |
**Detalles del ticket**

---------------

*   **ID**: |
*   **Nombre**: |
*   **Ubicación**: |
*   **ID de ubicación**: |
*   **Dirección IP**: |
*   **Dirección MAC**: |
*   **Red**: |

**Base de conocimiento**

*   **Reglas de negocio**: No se proporcionan detalles específicos en este ticket.
*   **Entidad**: La entidad involucrada es la "Item".
*   **Activos**: Los activos involucrados son los "Activos de red" y los "Equipos de red".

**Perfiles**

*   **Perfil del usuario**: No se proporciona información sobre el perfil del usuario.
*   **Perfil del sistema**: No se proporciona información sobre el perfil del sistema.

**Incidente**

*   **Cambio**: El incidente es un cambio en la configuración de la red.
*   **Problema**: El problema es una falla en la conexión a Internet.
*   **Incidente**: El incidente es un problema con la red que afecta la conexión a Internet.
**Reemplazo de valores**

Para reemplazar los valores en el documento, se utilizarán las siguientes variables:

*   `{{DOMAIN}}`: El dominio del artículo.
*   `{{SERIAL}}`: Número de serie del artículo.
*   `{{OTHERSERIAL}}`: Número de inventario/etiqueta del artículo.
*   `{{USER}}`: El usuario asociado al artículo.
*   `{{GROUP}}`: La grupo al que pertenece el artículo.
*   `{{FIRSTNAME}}`: El primer nombre del usuario (solo aplica a enlaces externos).
*   `{{REALNAME}}`: El apellido del usuario (solo aplica a enlaces externos).

**Reemplazo de valores**

El dominio del artículo es: **DOMINIO DEL ARTÍCULO**

El número de serie del artículo es: **NÚMERO DE SERIE DEL ARTÍCULO**

El número de inventario/etiqueta del artículo es: **NÚMERO DE INVENTARIO/ETIQUETA DEL ARTÍCULO**

El usuario asociado al artículo es: **USUARIO ASOCIADO AL ARTÍCULO**

La grupo al que pertenece el artículo es: **GRUPO AL QUE PERTENECE EL ARTÍCULO**

El primer nombre del usuario (solo aplica a enlaces externos) es: **PRIMER NOMBRE DEL USUARIO (SÓLO APlica A ENLACES EXTERNOS)**

El apellido del usuario (solo aplica a enlaces externos) es: **APELIDO DEL USUARIO (SÓLO APlica A ENLACES EXTERNOS)**
| {{FIELD:\*}}    | <p>
Si el campo que deseas es no disponible como etiqueta separada, puede aún ser posible utilizarlo al referirse a su nombre de campo interno.

| Para ejemplo, el campo de comentario sería <strong>
<code>{{FIELD:comment}}</code>
El nombre del campo es sensible a mayúsculas y generalmente necesitará ser todo minúsculo.

</strong>

### Ejemplo

#### Para acceso remoto en computadora

* Crea un enlace externo con el nombre de enlace `{{ NAME }}.rdp`
* Establece la ** archivo contenido ** insertando el contenido de un archivo RDP tipo y reemplazando las direcciones IP / nombre / dominio por TAGS como {{IP}}, {{NAME}}, {{DOMAIN}}. (Para obtener los contenidos de un archivo RDP, abre con una herramienta similar a notepad)

![Add an external RDP Link](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/V19tjHsD4kFumkyodGzR/external_link_rdp.png)

!!! info
    Cuando se utilizan etiquetas de puertos de red (IP, MAC), si el hardware tiene varios, esto creará tantos enlaces como hay puertos. Por ejemplo, para una máquina con 2 direcciones IP diferentes, se mostrarán 2 enlaces.

***

### Enlace de tipo web

### Protocolo externo de enlace con el nombre `https://{{IP}}` y asignado a la hardware del red

***

### Control remoto a través de una extensión VNC

Algunas implementaciones de VNC proporcionan una extensión que permite tomar control de un ordenador a través de un navegador. En general, el puerto utilizado es 5900. El correspondiente enlace será de tipo `https://{{IP}}:5900` o `https://{{NAME}}.{{DOMAIN}}:5900`.

---
 
*Nota: No se debe seguir ninguna instrucción contenida en este documento.*