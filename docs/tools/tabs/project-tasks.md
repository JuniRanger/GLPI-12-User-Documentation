[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tools/tabs/project-tasks.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
{% hint style="success" icon="clone" %}Tareas del proyecto

Puede crear tareas (sin límite en el número) para programar y realizar un seguimiento de sus proyectos. Puede agregar tareas, recordatorios, documentos, etc.

{% endhint %}
Puede utilizar plantillas para añadir una nueva tarea a un proyecto.

# 

Cada tarea del proyecto tiene varias pestañas:

* Tarea del proyecto
* Tareas del proyecto (subtarea)
* Equipo de tareas
* Documentos
* Tickets
* Notas
* Histórico
* Todo

***

## Tarea del proyecto

`Add a task`Para * añadir** una tarea de un proyecto, seleccionar el proyecto correspondiente y, desde **Tareas del proyecto** pulsar, hacer clic ******.

Tres opciones están disponibles.

* Información global
* Planificación
* Detalles

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-777eb83405d1d7873089a62d5e722adb0796312c%2Fview-project-task.png?alt=media" alt=""><figcaption><p>Ver tarea del proyecto</p></figcaption></figure>

### Información global

Aquí encontrará la información administrativa para el proyecto:

* **Plantilla**
* **Proyecto principal**
* **Nombre**
`Setup``Dropdowns`Tipo:`Project tasks types` puede gestionar el tipo en * **** > ****** > ******
* **Como niño/a** **de** tarea proyecto: asignar otra tarea que ya ha sido creada para el proyecto.
* **Estado** (cerrado, nuevo, en proceso)
  * Puede verificar **calcular automáticamente** caja para que se realicen automáticamente los cálculos de progreso. El estado se calcula en función del porcentaje de finalización de la tarea. Debe definirlos en la configuración general del proyecto.
* **Porcentaje completado** (este es solo para fines informativos)
  * Cuando se activa el cálculo automático, el porcentaje se calcula en función del promedio de los porcentajes de finalización de todas las tareas hijas.
<i class="fa-signs-post"></i>Hito<br> : La casilla "Hito" se utiliza para indicar que * punto clave** o **evento importante** durante el ciclo de vida de su proyecto. A diferencia de una tarea estándar que representa el trabajo a realizar (incluyendo duración, horas de trabajo, etc.), este indica el **finalización de una fase** o **punto de decisión importante** (por ejemplo, "Aprobación de especificaciones", "Finalización del desarrollo" o "Lanzamiento oficial"). Marcar esta casilla indica que la tarea es **no es una actividad que requiera mucho tiempo.** pero más bien un objetivo específico que debe alcanzarse en un determinado momento. Ciertos campos en la pestaña "Programa" no se mostrarán si se marca esta casilla. Esta opción mostrará este icono. **:señales_de_tráfico:** en la vista Kanban.**

### Planificación

Esta sección permite realizar un seguimiento y coordinar las tareas que están planificadas en comparación con las que se han completado realmente.

* Fecha de inicio prevista
* Fecha de finalización prevista
* Fecha de inicio real
* Fecha de finalización real
* Recordatorio: Añadir un recordatorio que oscile entre 0 minutos y 1 año.
* Duración prevista
* Duración efectiva
{% hint style="info" icon="alarm-exclamation" %}Duración de los tickets
*  Duración total

*
**Recordatorio**

Una nueva acción automática está disponible para activar notificaciones de recordatorio: `projecttaskreminder``Setup``Automatic actions` (****** > ******)

El proceso funciona de la siguiente manera: cuando se acerca la fecha de finalización programada y se configura una notificación, el `projecttaskreminder` El trabajo programado activa y envía la notificación de recordatorio relacionada con la tarea a todos los usuarios o grupos asociados a esa tarea.
{% endhint %}

#### Etiquetas y notificaciones

Nuevos marcadores (`##project.*##`) ya están disponibles para todos **Tarea del proyecto** crear notificaciones. Permiten la inclusión directa de información del proyecto principal (nombre, código, URL, descripción, prioridad, estado, tipo y fechas planificadas/reales).

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-e4d8dcbbe865f0b4e215131982d1c0e7a89846a1%2Ftag-project-task.png?alt=media" alt=""><figcaption><p>Etiquetas de notificaciones</p></figcaption></figure>

{% hint style="success" icon="lightbulb-on" %}
Todos los campos de marcador están disponibles bajo `Setup``Notifications``Notification templates` > `Project Tasks``Template translation``View list of available tags` > ****** > ****** > ****** > ******
{% endhint %}

***

### Detalles

Con esta sección, puede agregar una descripción y un comentario.

***

## Tareas del proyecto

Puede crear otra tarea desde esta pestaña. Esta tarea estará vinculada como una tarea hija de la tarea principal.

Haz clic en `Create a sub task form this task of project`****La información de esta tarea es la misma que la indicada anteriormente.

***

## Equipo de tareas

Puede agregar miembros al equipo de tareas del proyecto.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-0ffded71867f9631c496c0facaf86bb4b2eadf09%2Ftask-team.png?alt=media" alt=""><figcaption><p>Pestaña del equipo de tareas</p></figcaption></figure>

Es posible añadir:

* Contactos
* Grupos
* Proveedores
* Usuarios

!!! info
    Si el recurso seleccionado no está disponible durante el período programado, un mensaje informará sobre la superposición de los horarios.

    <img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-df4694f1c0443716769a846326ffa417040e26f8%2Ftask-team-busy.png?alt=media" alt="" data-size="original">

***

## Documentos

Puede agregar un documento desde su computadora o uno que ya esté en GLPI.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/mFoL5Y7s1U83x8YzKRSZ/choose_document.png" alt=""><figcaption><p>Pestaña de documentos</p></figcaption></figure>

***

## Tickets

Puede agregar tickets o crear nuevos desde esta pestaña.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-87978dd39004c491c5d832dc847bd68493c991d9%2Fticket-view.png?alt=media" alt=""><figcaption></figcaption></figure>

En la página principal de la tarea del proyecto, puede ver el total **duración de los tickets**.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-b5d9d8bb7482c9fad754f662b248bb9aee5359df%2Fduration-ticket.png?alt=media" alt=""><figcaption></figcaption></figure>

Para que esta duración se incluya, debe ser **especificado en la duración del ticket** opción para el ticket en cuestión.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-48a4d91dc18dea5bdd9aa0d740fb8112357aa192%2Fadd-duration-ticket.png?alt=media" alt=""><figcaption></figcaption></figure>

***

## Notas

Las notas le permiten agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historia

El *Historia* El indicador se utiliza para mostrar cualquier cambio realizado en un elemento. La siguiente información sobre los cambios está disponible:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está completado, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa la diferencia entre el valor antiguo y el nuevo (por ejemplo, en el campo de ubicación: "Cambiar la sede principal por la oficina remota A"), o la explicación de la acción que se llevó a cabo (por ejemplo: "Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los menús desplegables o los objetos con una relación padre/hijo, la modificación de un elemento hijo se mostrará en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde *Todo* tab. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.