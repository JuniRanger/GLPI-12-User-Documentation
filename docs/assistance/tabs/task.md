> Para consultar el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tabs/task.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Tarea

Una tarea es una unidad de trabajo que describe una acción que debe realizarse, por quién y cuándo. Se utilizan para realizar un seguimiento preciso del progreso de una solicitud o intervención.

Las tareas le permiten descomponer un ticket, cambio o proyecto en varias acciones rastreables, lo que garantiza una mejor distribución del trabajo y un seguimiento óptimo.

## Características principales

* **Vinculación a un objeto**: las tareas generalmente están vinculadas a un ticket, pero también pueden estar vinculadas a un problema, un cambio o un proyecto.
* **Descripción**: campo libre para detallar lo que se debe hacer.
* **Asignación**: una tarea se puede asignar a un técnico, un grupo o dejarse sin asignar.
* **Programación**: puede especificar una fecha y hora de inicio y fin planificadas.
* **Estado**: le permite realizar un seguimiento de si la tarea está pendiente, en curso o completada.
* **Tiempo invertido** (opcional): permite registrar el tiempo realmente invertido en la tarea.
* **Notificaciones**: permite enviar notificaciones cuando se crean o modifican nuevas tareas.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-368271c04a6539a4db87b569b965273263d52d63%2Fimage%20(14).png?alt=media" alt=""><figcaption><p>Ver tarea</p></figcaption></figure>

## Descripción de cada campo

<table><thead><tr><th width="172" data-type="image">Icono</th><th>Explicación</th></tr></thead><tbody><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8w6X8VPJfVlUYFsFm7wF/followup_template.svg">followup_template.svg</a></td><td>Utilice una plantilla si existe alguna (consulte <a href="#task-template">plantilla de tarea</a> para obtener más información)</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/KnbgtDyyMjrVNdr0p3WK/date_task.svg">date_task.svg</a></td><td>Programe la tarea (día/mes/año y hora)</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/v7QnsJHm4czGBMCdDy0K/category.svg">category.svg</a></td><td>Agregue una <a href="#task-categories">categoría de tarea</a></td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ySDJrUyvthlJN7ZDJ4jq/status_task.svg">status_task.svg</a></td><td>Actualice el estado (Información, Pendiente, Hecho)</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/XRbzx0XAWfBQ3S0UC1cP/private_followup.svg">private_followup.svg</a></td><td>Cambiar a tarea pública o <a data-footnote-ref href="#user-content-fn-1">privada</a> (Puede especificar en <strong><code>Configuración</code></strong> > <strong><code>General</code></strong> > <strong><code>Valores predeterminados</code></strong> > <strong><code>Asistencia</code></strong> si las tareas deben marcarse como privadas o públicas de forma predeterminada).</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WY7YewyzuP2r1RBIqJmH/save_add_knowledgebase.svg">save_add_knowledgebase.svg</a></td><td>Guardar y agregar a la base de conocimiento</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Q6DTcs4lg4D24TzLY0kw/duration_task.svg">duration_task.svg</a></td><td>Estimación de duración</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/orUnzFjNJDkff7tH2y50/user.svg">user.svg</a></td><td>Usuario asignado a la tarea</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/mvGBNzCUMvs7AgjfRpY9/group.svg">group.svg</a></td><td>Grupo asignado a la tarea</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/uYSNXeeZT422a3h2NOJ1/plan_task.svg">plan_task.svg</a></td><td>Planificar esta tarea :<br>- Fecha de inicio<br>- Periodo<br>- Recordatorio</td></tr></tbody></table>

!!! tip
    La información ingresada en los campos de "planificar esta tarea" está vinculada al calendario, ya que es posible crear una tarea sin programarla. Por lo tanto, este campo es opcional. Sin embargo, si una tarea se programa en "Programar", los valores serán idénticos.

## Plantilla de tarea

Las plantillas simplifican el proceso de creación de una tarea (para tareas recurrentes, por ejemplo). Al crear una tarea, simplemente seleccione la plantilla adecuada y la información se completará automáticamente.

#### Crear una plantilla

Puede crear una plantilla yendo a **`Setup`** > **`Dropdowns`** > **`Assistance`** > **`Task templates`** o creando una tarea directamente desde un ticket, proyecto o cambio.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-0be976d33cc1a8d6c2b1c99af07205f7ff5d006d%2Fimage%20(1)%20(5).png?alt=media" alt=""><figcaption><p>Agregar plantilla de seguimiento</p></figcaption></figure>

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/76o7Bw77rSXurkXRHYWL/creation_task_template.png" alt=""><figcaption><p>Ver plantilla de seguimiento</p></figcaption></figure>

* **Nombre**: Aparecerá en la lista de plantillas
* **Comentarios**: Opcional
* **Contenido**: Puede usar variables (haga clic en una variable disponible para ver la lista) y personalizar su contenido usando la barra de formato
* **Categoría de tarea**: Seleccione la [categoría de tarea](#task-categories) en la lista desplegable
* **Estado**: agregue un estado por defecto para su plantilla (Información, Por hacer, Hecho)
* **Privado**: Define si esta tarea es pública o privada[^1]
* **Duración**: Indique la duración de la tarea (máximo 100 horas)
* **Por**: El usuario asignado a la tarea. Selecciónelo de la lista desplegable.
* **Grupo**: El grupo asignado a la tarea. Selecciónelo de la lista desplegable.
* **Motivo de espera**: Indique si el ticket/cambio/proyecto debe ponerse en espera después de guardar la tarea. Consulte [motivo de espera](https://help.glpi-project.org/glpi-12/assistance/tabs/pending-reason.md) para obtener más información.

## Categorías de tareas

Puede crear categorías de tareas. Estas se pueden exportar con fines estadísticos, por ejemplo.

#### Crear una categoría de tarea

Puedes crear una categoría yendo a **`Setup`** > **`Dropdowns`** > **`Assistance`** > **`Task categories`** o creando una tarea directamente desde un ticket, proyecto o cambio.<br>

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-5856b0b28edc47a8b390105f364161ffecfd4dda%2Fimage%20(2)%20(2).png?alt=media" alt=""><figcaption><p>Agregar categoría</p></figcaption></figure>

* Haz clic en **`+ Add`**
* Ingrese el **nombre**
* Defina si esta categoría es una subcategoría de otra categoría.
* Seleccione **activo sí**
* Puede definir si esta categoría debe agregarse a las categorías de la **base de conocimiento**

Una vez creada la categoría, puede agregar una subcategoría y añadir una traducción.

[^1]: Solo las personas autorizadas para ver tareas privadas (**`Administration`** > **`Profiles`** > *`My_profile`* > **`Assistance`** > **`Follow-ups/Tasks`**) podrán verlas.


---