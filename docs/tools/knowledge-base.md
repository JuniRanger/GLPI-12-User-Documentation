[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tools/knowledge-base.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
{% hint style="success" %}Base de conocimiento

La base de conocimiento de GLPI tiene dos objetivos principales:


#  Recopilar el conocimiento interno para los técnicos;
* Proporcionar información en forma de una sección de preguntas frecuentes pública para que los usuarios puedan resolver problemas sencillos por sí mismos.

*
Solo los artículos de la sección de preguntas frecuentes pública son visibles para los usuarios de la interfaz simplificada. Los demás elementos solo son visibles para los técnicos a través de la interfaz estándar.
{% endhint %}

Cada artículo de la base de conocimiento debe tener uno o más destinatarios, ya sean entidades, grupos, perfiles o usuarios, para que sea legible.

Mientras un artículo no tenga un destinatario específico, solo será visible para su autor y estará marcado como `Not published` <i class="fa-eye-slash">:cerrar_ojos:</i> y aparece en `Unpublished articles` ![](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-41f512b6e048e1193a317bc154cd5d87cb81c25e%2Fimage%20\(17\)imagen.png?alt=media) en la página de inicio de la base de conocimiento.

También es posible adjuntar documentos a los artículos de la base de conocimiento.

!!! info

    * La aplicación de la segmentación se aplica de la misma manera, independientemente de si el artículo se encuentra en las preguntas frecuentes o solo en la base de conocimiento.
    [Puede publicar un artículo para todos, dirigiendo la publicación a la entidad raíz. ](permisosfile:///#autorisations)*  Existen varias opciones.
    {% endhint %}Un artículo puede hacerse visible durante un período definido especificando una fecha de inicio y una fecha de finalización.
!!! warning

    * 
    Los elementos que no deben interpretarse cuando se muestran pueden definirse con el estilo predefinido (`<pre>` en HTML). Etiquetas como `<VirtualHost>` puede insertarse y se mostrará. Otras etiquetas HTML (`<TAG>...</TAG>`) puede desaparecer durante la edición; para tener una visibilidad completa del texto, puede cambiar al modo HTML, donde todos los elementos serán visibles. El navegador también puede modificar el contenido de forma dinámica (cambios de formato, adiciones de etiquetas) durante la edición.

***

## Creación de artículos

`Tools`De `Knowledge Base``+ Add`*  > ******, haga clic ****** en la parte superior de la pantalla.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-1a2bf17efbaf03527c1f7f9a3162b5cdae27dea1%2Fkb-add.png?alt=media" alt=""><figcaption><p>Creación de un artículo</p></figcaption></figure>

En esta página, puede agregar:

* Un icono (de una lista predefinida o puede añadir sus propios iconos)
* Un título
* Contenido
* Traduce
* Un programa centrado en la visibilidad

### Formato

El `/`**** El comando le permite mostrar las diferentes opciones disponibles:

* Encabezado (1, 2 y 3)
* Lista con viñetas
* Lista numerada
* Cita
* Bloque de código
* Tabla
* Separador
* Imagen
* Vídeo

También puede formatear su texto resaltando el texto y utilizando la barra de herramientas contextual:

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-6fc1daa2a4095c0558bce889ebbd8b461bb6e061%2Fformatting-bar.png?alt=media" alt=""><figcaption></figcaption></figure></div>

o utilizando atajos:

| Atajo | Efecto    |
| -------- | --------- |
| CTRL + b | Negrita      |
| CTRL + i | Cursiva    |
| CTRL + u | Subrayar |
| CTRL + e | Código      |

### Agregar / Desvincular un documento

{% stepper %}
{% step %}

#### Agregar

Es posible agregar un documento desde su computadora o vincular un documento existente.

`+ Add a document`Haz clic * ****
`Upload a file`Seleccionar `Link a document`* ** para elegir uno de su ordenador o ****** para elegir uno de la biblioteca de documentos. Si sube un documento desde su computadora, puede agregar una descripción (opcional).

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f6b16c526bd32fccf1688f9951f6bcaa444ca4c1%2Fkb-add-doc.png?alt=media" alt=""><figcaption><p>Cargar un documento</p></figcaption></figure>

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-d2346d4f2ffd430587119ae907d8bbbbf37f1bc0%2Fkb-link-doc.png?alt=media" alt=""><figcaption><p>Enlazar un documento existente</p></figcaption></figure>
{% endstep %}

{% step %}

#### Desvincular

`Unlink`Para desvincular un documento, haga clic en la "X" que aparece junto al documento, y luego haga clic en. * ****.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-00096b0416c81e6c5b130c2e0c6a6707067a4367%2Fkb-unlink-doc.png?alt=media" alt=""><figcaption></figcaption></figure>
{% endstep %}
{% endstepper %}

### Enlazar / Desenlazar un elemento

{% stepper %}
{% step %}

#### Enlace

Es posible vincular un elemento de GLPI (aplicación, ordenador, incidencia, etc.).

`Link to another`Haz clic * **** elemento
{% hint style="info" %}Seleccione el elemento deseado de la lista desplegable.

{% endhint %}
Puede vincular varios elementos de diferentes tipos.
* 

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f952f97732088521100117ad10a93f4880ff55c7%2Fkb-link-element.png?alt=media" alt=""><figcaption><p>Enlazar un elemento</p></figcaption></figure>
{% endstep %}

{% step %}

#### Desvincular

`Unlink`Para desvincular un elemento, haga clic en la "X" que aparece junto al elemento en cuestión, y luego haga clic en. * ****.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-83c3a61db94353ece566749ff08e8121b2e037cb%2Fkb-unlink-element.png?alt=media" alt=""><figcaption><p>desvincular un elemento</p></figcaption></figure>
{% endstep %}
{% endstepper %}

### Agregar / Eliminar una traducción

{% stepper %}
{% step %}

#### Agregar

* Para traducir un artículo, haga clic en "Traducción" que se encuentra debajo del título del artículo.
* Seleccione el idioma deseado.
* Traduce el título.
* Proceda con la traducción del documento.
`Save`Haz clic * ****.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-e887a9abe51bb07937191820c3aba27703006d7a%2Fkb-add-translation.png?alt=media" alt=""><figcaption><p>Añadir una traducción para un artículo</p></figcaption></figure>
{% endstep %}

{% step %}

#### Eliminar

* Para eliminar una traducción, haga clic en "Traducciones".
* Seleccione el idioma deseado.
* Haz clic en el icono de la papelera.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f0d9c464d0462b38266fe73f13611d9094aa23ba%2Fkb-delete-translation.png?alt=media" alt=""><figcaption><p>Eliminar una traducción para un artículo</p></figcaption></figure>
{% endstep %}
{% endstepper %}

***

<i class="fa-ellipsis-vertical">Gestión de artículos

La gestión de artículos se realiza a través del artículo. </i>:ellipsis-vertical:##  menú

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f4933931eb0f78a2458f7a6d0b0363254d742b7f%2Fkb-options.png?alt=media" alt=""><figcaption><p>Menú de administración</p></figcaption></figure>

### Historia y Restauración

#### Historia

Permite visualizar las modificaciones realizadas por usuarios autorizados (traducción, modificación de artículos, adición de documentos, etc.).

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-43547aa73f4eb477dd9e9f414321f06130d42a47%2Fkb-history.png?alt=media" alt=""><figcaption></figcaption></figure>

#### Restauración

Desde el historial, puede ver el contenido de una versión que le interese. Los cambios realizados se mostrarán en el artículo utilizando códigos de color:

* **Verde**: el **nuevo** valores
* **Red**: el **eliminado** valores
* **Gris**: **sin cambios** valores

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-7e5c4ace897efc387b3ab468b740e42ef5eb93e1%2Fkb-restore.png?alt=media" alt=""><figcaption><p>Restauración de artículos</p></figcaption></figure>

Luego podrá hacer clic en el icono de restaurar. <img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-94008577c2da0478e8fd228f134d6feeefd1907a%2Frestore.png?alt=media" alt="" data-size="line"> para cargar el artículo con esa versión.

### Comentarios

Añadir comentarios para el artículo deseado. Este comentario será visible desde el artículo haciendo clic en **Comentario** bajo el título del artículo.

### Catálogo de servicios

Desde este menú, es posible:

* Mostrar este artículo en el catálogo de servicios
* **Guardar** a la parte superior del catálogo de servicios
* Mostrar una descripción
* Clasifique este artículo en **categoría**

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-d02248e6e5da30fc63cbb8cf1e1545736c62119a%2Fkb-catalog-services.png?alt=media" alt=""><figcaption><p>Opciones del catálogo de servicios</p></figcaption></figure>

### Permisos

Los permisos identifican quién puede ver el artículo. Puede seleccionar entidades, grupos, perfiles o usuarios.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-e9cc7a031460eefbb5197c147d6552d10cc3f218%2Fkb-permissions.png?alt=media" alt=""><figcaption><p>Permisos</p></figcaption></figure>

También puede mostrar opciones adicionales para grupos y perfiles, que le permitirán indicar la entidad en la que se mostrará el artículo.

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-2359e5aff85ee9b232c3d5d459702ecef39122d3%2Fkb-options-permissions.png?alt=media" alt="" width="536"><figcaption></figcaption></figure></div>

### Compartir

Compartir, por otro lado, le permite transmitir un artículo de la base de conocimiento a través de un enlace público. Este enlace será visible para cualquier persona que tenga el enlace (siempre y cuando también tenga acceso a la subred donde se encuentra su instancia de GLPI). Para direcciones locales, solo los usuarios con acceso a la red local podrán ver el artículo compartido. Para instancias públicas, el enlace será visible para todos.

Puede copiar el enlace utilizando <i class="fa-copy">:copia:</i> icono o regenerar un enlace utilizando <i class="fa-arrows-rotate-reverse">:flechas-rotar-en-sentido-contrario:</i>.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-3ac62ca57c5aaa2f1ed14e852561e26a2842526e%2Fkb-share.png?alt=media" alt=""><figcaption><p>Compartir un artículo</p></figcaption></figure>

### Visibilidad programada

Puede programar la visibilidad de un artículo especificando fechas de inicio y fin.

* Si solo se establece la fecha de inicio, el artículo será visible a partir de esa fecha, sin límite de fin.
* Si solo se indica la fecha de finalización, el artículo estará disponible desde la fecha de su publicación hasta la fecha de finalización indicada.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-d219d0f32d0af86db7912774a2b178c411b7d8f1%2Fkb-visibility.png?alt=media" alt=""><figcaption><p>Visibilidad del artículo</p></figcaption></figure>

### Añadir a las Favoritas

Añadir a las favoritas permite una recuperación rápida al navegar por la base de conocimiento.

### Añadir a las Preguntas Frecuentes

Añadir a las Preguntas Frecuentes permite agregar un artículo que sea visible desde la interfaz simplificada.

### Eliminar un Artículo

Eliminar el artículo resulta en su eliminación permanente. No podrá deshacer esta acción.

`+ - ~ < > * ” ” ()`**

## Opciones de búsqueda

El motor de búsqueda de la base de conocimiento proporciona operadores para búsquedas complejas: *.

<table><thead><tr><th width="277">Expresión</th><th>Descripción</th></tr></thead><tbody><tr><td><code>+</code></td><td>La palabra debe estar presente</td></tr><tr><td><code>-</code></td><td>La palabra no debe estar presente.</td></tr><tr><td><code></code></td><td></td>eliminar la extensión</tr><tr><td><code></code>" "</td><td></td>La secuencia debe ser buscada literalmente</tr><tr><td><code></code>&#x3C; ></td><td></td>definir el orden de los elementos de búsqueda</tr><tr><td><code></code>()</td><td></td>grupo cuando se utilizan los símbolos "<" y ">"</tr></tbody></table>*

**Ejemplos** :

<table><thead><tr><th width="288">Ejemplo</th><th>Descripción</th></tr></thead><tbody><tr><td><code>fallo de la impresora</code></td><td>Buscar líneas que contengan al menos una de estas palabras</td></tr><tr><td><code>+impresora +fallo</code></td><td>Buscar líneas que contengan ambas palabras</td></tr><tr><td><code>+correo thunderbird</code></td><td>Buscar líneas que contengan la palabra <em>correo electrónico</em> pero las líneas que tengan un mayor número de palabras también <em>Thunderbird</em></td></tr><tr><td><code>+correo electrónico - Outlook</code></td><td>Buscar líneas que contengan la palabra <em>correo electrónico</em> pero no palabra <em>Outlook</em></td></tr><tr><td><code>+correo electrónico +(>Thunderbird &#x3C; Outlook)</code></td><td>Buscar líneas que contengan la palabra <em>correo electrónico</em> y <em>Thunderbird</em>, o <em>correo electrónico</em> y <em>Outlook</em>, en cualquier orden, pero clasificar <em>correo thunderbird</em> mayor que <em>correo electrónico Outlook</em></td></tr><tr><td><code>abierto</code></td><td><em>Buscar líneas que contengan palabras como </em>openoffice<em>, </em>openwriter<em>, </em>openbar<em>, </em>openphp</td>...</tr><tr><td><code></code>"suite de OpenOffice"</td><td><em>Buscar líneas que contengan exactamente una oración. </em>suite de OpenOffice</td></tr></tbody></table>*


---