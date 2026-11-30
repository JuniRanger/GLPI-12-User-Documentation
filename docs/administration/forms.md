> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/forms.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Formularios

Desde GLPI 11, los formularios son nativos, por lo que el complemento formcreator ya no es necesario. Los formularios deben migrarse de formcreator a formularios.

## Migración de formcreator a formularios

!!! warning
    La migración de formularios debe realizarse desde la base de datos de GLPI 10. No es posible importar formularios de GLPI 10 a GLPI 11.

Al migrar su instancia a GLPI 11, el complemento formcreator debe estar instalado. Una vez completada la migración, ingrese el comando en modo `CLI` desde su carpeta de GLPI:

`php bin/console migration:formcreator_plugin_to_core`

***

## Formularios por defecto

Hay dos formularios precreados por defecto:

* Reportar un incidente
* Solicitar un servicio

![view home self-service profile](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ef1JZcYlJYQ8ljiXv1HB/forms_view_self_service.png)

Estos 2 formularios son accesibles para todos. Se pueden desactivar, eliminar o modificar.

***

## Lista de formularios

La lista de formularios está disponible en **Administración** > **Formularios**. También serán visibles desde **Asistencia** > **Catálogo de servicios**. Esta pestaña se refiere a la página de inicio del perfil de autoservicio (consulte [Catálogo de servicios](https://github.com/glpi-network/gitbook/blob/develop/modules/assistance/service-catalog.md)).

![List of forms](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/XR5hLXtots513uuGvBvr/forms_list.png)

***

## Opciones de formularios

Al crear un formulario (mediante **+ Agregar**), habrá varias opciones disponibles para personalizar y facilitar al máximo la experiencia del usuario.

![Add a new form](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/61ciFWQY6QHekeLY1dXY/add_form.png)

### Personalizar el formato

Hay herramientas disponibles para personalizar la organización de los formularios

![Customize the formatting](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/2s7rt9473WHraxR30DWZ/custom_formatting.png)

1. Agregar una nueva pregunta
2. Agregar un comentario
3. Agregar una nueva sección
4. Agregar un diseño horizontal

Puede mover las preguntas para reorganizar el formulario

![Reorganize your forms](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/nt8RbjePPHn5F2aD4hlX/move_question.png)

Existen herramientas para reorganizar una sección completa

![Option for sections](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/hW1IKHuQh5gbzawL8Bbk/section_option.png)

### Información básica

* Modifique el título del formulario en el archivo **Underlined form** (este título será visible para las personas con acceso al formulario)
* Agregue una **description** para simplificar el uso del formulario (esta descripción será visible para las personas con acceso al formulario)

### Agregar preguntas

Cada pregunta tiene su propio campo **title** (identificado como nueva pregunta) y será **visible para el usuario**. Cada pregunta **se puede hacer obligatoria** para que el usuario deba rellenar el campo para validar el formulario

En realidad, existen varios tipos de preguntas posibles:

* **Respuesta corta**: Campo de texto con longitud limitada y sin formato (negrita, cursiva, color, etc.).

![Short answer option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/GANBS6MJ17wCgpzttlO8/short_answer.png)

Este campo tiene opciones adicionales:

* *Texto*: Permite ingresar texto (alfanumérico)
* *Correos electrónicos*: Permite ingresar únicamente direcciones de correo electrónico
* *Número*: Permite ingresar únicamente caracteres numéricos
* **Respuesta larga**: campo limitado a 65,535 caracteres. El formato de este campo puede ser personalizado por el usuario (negrita, cursiva, color, etc.)

![Long answer option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/KSU4OMQAOUHxCIngVNpb/long_answer.png)

* **Fecha y hora**: una fecha y/o hora

![Date and time option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/FuoCMkUnP3MGFuIqorE6/date_and_time.png)

Este campo tiene opciones adicionales:

* *Fecha/hora actual*: Usa la fecha y/o hora actual y no permite que el usuario la cambie (deje la casilla desmarcada para permitir que el usuario especifique la fecha/hora que desee).
* *Fecha*: Especifique solo la fecha (sin la hora).
* *Hora*: Especifique la hora del día.
* **Actores**: agregue uno o más usuarios/grupos/proveedores referenciados en GLPI

![Actors option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/5iidL0gxqPRmWaagXp87/actors.png)

Este campo tiene opciones adicionales:

> * *Solicitantes / Observadores / Asignados*: cada usuario / grupo / proveedor que se agregue se prellenará en el ticket de acuerdo con el tipo de actor que se elija. Se puede preseleccionar un usuario/grupo/proveedor que el usuario pueda modificar o no.
> * *Permitir múltiples actores*: permite múltiples selecciones (permite grupos, usuarios y proveedores en el mismo campo).

!!! warning
    Si desea permitir que el usuario seleccione múltiples tipos de actores, deberá crear tantas preguntas como actores desee. Una pregunta de actor solo puede contener un tipo de actor.

* **Urgencia**: agregar una urgencia (muy baja, baja, media, alta, muy alta)

![Urgency option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/hyfnTIABRcwRAp0AYyNg/urgency.png)

* **Tipo de solicitud**: seleccionar el tipo de solicitud (incidente o solicitud)

![Request type option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/U68ekCrsU65DZHggmul8/request_type.png)

* **Documento**: agregar un documento

![Document option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/msBTjt2un1roOwcvvV86/document.png)

!!! danger
    Es posible autorizar la adición de documentos para usuarios no autenticados. Deberá permitir las importaciones de archivos para usuarios anónimos desde **`Setup`**> **`General`** > **`General setup`** > **`Allow unauthenticated uploads`**\
    **Desaconsejamos encarecidamente utilizar esta opción si su GLPI es accesible desde Internet. Úselo bajo su propio riesgo.**

* **Radio**: configurar una lista de respuestas. El usuario solo podrá seleccionar una respuesta.

Se puede agregar una descripción adicional para facilitar la elección del usuario.

![Radio option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/wJ7IVLCBU2JzkwWmtoIy/radio.png)

* **Casilla de verificación**: configurar una lista de respuestas. El usuario podrá seleccionar múltiples respuestas.

Se puede agregar una descripción adicional para facilitar la elección del usuario.

![Checkbox option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/f4mVSMJkpmfNBHbPLkaR/checkbox.png)

* **Desplegable**: configura una lista desplegable para seleccionar una o más respuestas

![Dropdown option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/D6pbFCo7goMYdoC9Ma41/dropdown.png)

Este campo tiene una opción adicional:

> * *Permitir múltiples opciones*

* **Elemento**: Permite seleccionar diferentes objetos de GLPI

![Item option](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/BUjF61Lz5Lymgzd0OXRi/item.png)

Este campo tiene opciones adicionales

**Dispositivos de usuarios**: permite al usuario seleccionar sus propios Activos

**Objetos de GLPI** disponibles:

<details>

<summary>Activos</summary>

* Computadoras
* Monitores
* Dispositivos de red
* Periféricos
* Teléfonos
* Impresoras
* Licencias
* Certificados
* Activos no administrados
* Dispositivos
* Software
* Modelos de cartuchos
* Modelos de consumibles
* Líneas
* Dispositivos pasivos
* PDU

</details>

<details>

<summary>Asistencia</summary>

* Tickets
* Cambios
* Problemas
* Tickets recurrentes

</details>

<details>

<summary>Gestión</summary>

* Presupuestos
* Proveedores
* Contactos
* Contratos
* Documentos
* Proyectos
* Certificados
* Dispositivos
* Bases de datos

</details>

<details>

<summary>Herramientas</summary>

* Recordatorios
* Feed RSS

</details>

<details>

<summary>Administración</summary>

* Usuarios
* Grupos
* Entidades
* Perfiles

</details>

**Listas desplegables** disponibles:

<details>

<summary>Comunes</summary>

* Ubicaciones
* Estados de los elementos
* Fabricantes
* Listas negras
* Contenido de correo en lista negra
* Filtros predeterminados

</details>

<details>

<summary>Asistencia</summary>

* Categoría ITIL
* Categorías de tareas
* Plantillas de tareas
* Tipos de soluciones
* Plantillas de soluciones
* Plantillas de aprobación
* Fuentes de solicitudes
* Plantillas de seguimiento
* Estados de proyectos
* Tipos de proyecto
* Tipos de tareas de proyecto
* Plantillas de tareas de proyecto
* Plantillas de eventos externos
* Categorías de eventos
* Motivo de pendiente
* Categorías del catálogo de servicios
* Pasos de aprobación

</details>

<details>

<summary>Tipo</summary>

* Tipos de computadoras
* Tipos de redes
* Tipos de impresoras
* Tipos de monitores
* Tipos de dispositivos
* Tipos de teléfonos
* Tipos de licencias
* Tipos de cartuchos
* Tipos de consumibles
* Tipos de contratos
* Tipos de contactos
* Tipos genéricos
* Tipos de sensores
* Tipos de memoria
* Tipos de terceros
* Tipos de interfaz (Disco duro...)
* Tipos de gabinetes
* Tipos de fuente de alimentación para teléfonos
* Sistemas de archivos
* Tipos de certificados
* Tipos de presupuesto
* Tipos de tarjetas SIM
* Tipos de línea
* Tipos de rack
* Tipos de PDU
* Tipos de dispositivos pasivos
* Tipos de clústeres
* Tipo de instancia de base de datos

</details>

<details>

<summary>Modelos</summary>

* Modelos de computadoras
* Modelos de redes
* Modelos de impresoras
* Modelos de monitores
* Modelos de periféricos
* Modelos de teléfono
* Modelos de cámara de dispositivo
* Modelos de funda de dispositivo
* Modelos de control de dispositivo
* Modelos de unidad de dispositivo
* Modelos genéricos de dispositivo
* Modelos de tarjeta gráfica de dispositivo
* Modelos de disco duro de dispositivo
* Modelos de memoria de dispositivo
* Modelos de tarjeta madre
* Modelos de otros componentes
* Modelos de fuente de alimentación de dispositivo
* Modelos de procesador de dispositivo
* Modelos de tarjeta de sonido de dispositivo
* Modelos de sensor de dispositivo
* Modelos de rack
* Modelos de gabinete
* Modelos de PDU
* Modelos de dispositivos pasivos

</details>

<details>

<summary>Máquinas virtuales</summary>

* Sistemas de virtualización
* Modelos de virtualización
* Estados de la máquina virtual

</details>

<details>

<summary>Gestión</summary>

* Encabezado de documento
* Tipos de documento
* Criticidades de negocio
* Categorías de instancias de base de datos

</details>

<details>

<summary>Herramientas</summary>

* Categorías de la base de conocimiento

</details>

<details>

<summary>Calendarios</summary>

* Calendarios
* Horarios de cierre

</details>

<details>

<summary>Sistemas operativos</summary>

* Sistemas operativos
* Versiones de los sistemas operativos
* Service packs
* Arquitecturas de los sistemas operativos
* Ediciones
* Kernels
* Versiones de kernels
* Fuentes de actualización

</details>

<details>

<summary>Redes</summary>

* Interfaces de red
* Redes
* Tipos de puertos de red
* VLANs
* Operadores de línea
* Tipos de dominio
* Relaciones de dominio
* Tipos de registros
* Tipos de fibra

</details>

<details>

<summary>Gestión de cables</summary>

* Tipos de cables
* Hilos de cables
* Modelos de zócalos

</details>

<details>

<summary>Internet</summary>

* Redes IP
* Dominios de internet
* Redes Wifi
* Nombres de redes

</details>

<details>

<summary>Software</summary>

* Categorías de software

</details>

<details>

<summary>Usuario</summary>

* Títulos de usuarios
* Categorías de usuario</details>

<details>

<summary>Reglas de asignación de autorizaciones</summary>

* Criterios LDAP</details>

<details>

<summary>Unicidad de campos</summary>

* Valores ignorados para la unicidad</details>

<details>

<summary>Autenticaciones externas</summary>

* Almacenamiento de campos del inicio de sesión en la petición HTTP</details>

<details>

<summary>Gestión de energía</summary>

* Conectores</details>

<details>

<summary>Dispositivo</summary>

* Tipos de dispositivos
* Entornos de dispositivos

</details>

<details>

<summary>Cámara</summary>

* Resoluciones
* Formatos de imagen

</details>

<details>

<summary>Otros</summary>

* Proveedores de USB
* Proveedores de PCI
* Categorías de webhook

</details>

### Configurar la visibilidad

Se pueden especificar condiciones de visibilidad para una pregunta en función de la respuesta a una pregunta anterior.

Por ejemplo, un usuario reporta un problema con una impresora. Dependiendo de la ubicación (tipo de pregunta **Item** > **Dropdowns** > **Common - Locations**), el formulario podría ser condicional para mostrar solo una lista de impresoras vinculadas a esa ubicación.

![Configure the visibility](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/fLbRcVxYj9mkwffFGozS/answer_visibility.png)

Puede indicar si la pregunta debe mostrarse u ocultarse según los criterios elegidos.

![Choose your condition](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/VaumM4uRUTNeDeENb32P/which_question.png)

Los tipos de condición disponibles:

* *Siempre visible*
* *Visible si...*
* *Oculto si...*

Seleccione la pregunta de la lista desplegable

Seleccione la condición:

* *Es visible*
* *No es visible*
* *Es igual a*
* *No es igual a*
* *Contiene*
* *No contiene*
* *Coincide con la expresión regular*
* *No coincide con la expresión regular*

Ingrese el valor deseado según sea necesario.

### Aprobación condicional

Es posible configurar una Aprobación condicional (solo en campos de respuesta corta/larga) utilizando una `Regular expression`. Esto obliga al usuario a ingresar una respuesta condicional, como una cierta cantidad de dígitos, un máximo de 30 caracteres, etc.

En este ejemplo, la respuesta esperada es una secuencia de 6 números

![Add a conditionnal Approval](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/wkFonm8xXd35pYZYveTt/conditionnal_validation.png)

Si la respuesta ingresada no es adecuada, aparecerá un mensaje de error rojo durante la Aprobación.

![Error conditionnal Approval](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/wm2uPeIHUGvlDU3oYYds/error_validation.png)

### Visibilidad del botón de envío

Para garantizar que el formulario se llene con la mayor precisión posible, también es posible especificar condiciones para la visibilidad de un formulario. Si no se cumplen ciertas condiciones, el botón de envío no estará visible y el usuario no podrá enviar el formulario.

Esto se puede utilizar, por ejemplo, para evitar que un campo con una opción predeterminada se deje en blanco a pesar de ser obligatorio.

Las condiciones se pueden crear utilizando los operadores lógicos Y/O.

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8SFuAyNLaYkm1kja9uto/submit_button_visibility.png" alt="Submit button visibility"></div>

***

## Catálogo de servicios

El catálogo de servicios le permite hacer que un formulario sea visible en la pestaña **Asistencia** > **Catálogo de servicios** y desde la página de inicio de un portal de autoservicio.

![View service catalog](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/feXePYI31DEMrpPXOIyq/service_catalog.png)

### Personalización

Puede agregar:

* Una descripción que será visible en el mosaico del formulario
* Una ilustración (desde un catálogo o puede cargar una)

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/EwReoOtwqmWWEe4n8x6Z/illustation_form.png" alt="Add an illustration of the catalog"></div>

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/vBE1IzZuNTLas8gsvjzm/custom_illustration_form.png" alt="Add a custom illustration"></div>

### Categoría

Puede crear una categoría (y subcategorías) para facilitar la selección de un formulario (por ejemplo, todos los formularios de TI, todos los formularios de RR. HH., etc.).

![Add a form's category](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/sdTTIRa0H4fbPi0wVKP8/form_category.png)

Puede seleccionar la categoría en la lista desplegable o crear una nueva haciendo clic en **+**

!!! tip
    Las categorías se gestionan en **Configuración** > **Desplegables** > **Catálogo de servicios**

También es posible fijar el formulario en el catálogo de servicios (con o sin categoría) para que esté disponible directamente para los usuarios.

***

## Control de acceso

El control de acceso le permite determinar quién puede usar el formulario. Puede ser público o privado, visible para usuarios, grupos o perfiles.

![Access control view](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/CMj4O14Ppj0PvWQxxL1o/access_control.png)

!!! warning
    Si necesita especificar una condición de visibilidad desde una entidad, simplemente debe crear el formulario en la entidad deseada

### Acceso público

El acceso público permite que todos los usuarios con el enlace del formulario accedan a él para enviar su solicitud. Si marca la casilla `allow unauthenticated users`, también puede permitir que los usuarios que no tienen una cuenta de GLPI utilicen el formulario.

!!! tip
    Si la casilla `allow unauthenticated users` está marcada, los usuarios autenticados ya no verán este formulario

### Acceso privado

El acceso privado le permite filtrar la visibilidad del formulario. Puede estar condicionado a usuarios y/o grupos y/o perfiles. Se permite la selección múltiple.

Si todos los usuarios deben tener acceso al formulario, puede usar la opción de todos los usuarios en la lista desplegable.

!!! tip
    Cuando su selección esté completa, podrá ver la lista de personas que tienen acceso al formulario

    <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/jGXVB7aIQzK7wPXRQ5ha/matching_criteria.png" alt="List of users allowed to see the form" data-size="original">

Si ve este mensaje, esto significa que los usuarios no autenticados no tienen permitido ver ciertos objetos de GLPI contenidos en ciertas preguntas. Por lo tanto, debe revisar la(s) pregunta(s) para modificarlas y evitar un error al enviar el formulario por parte de usuarios no autenticados.

![Error form](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/rjyI786SI553sjDir7Il/error_form.png)

***

## Elemento a crear

Esta pestaña le permite personalizar los diversos campos del elemento que se va a crear (Entidad, prioridad, actores, etc.).

Puede crear varios elementos desde el formulario:

* Tickets
* Cambios
* Problemas

Puede permitir la creación de múltiples elementos desde el mismo formulario.

### Condiciones

Es posible especificar condiciones de creación.

Por ejemplo, si el usuario responde **sí** a la pregunta "**¿Es este problema recurrente?**", el formulario podría crear un Problema en lugar de un Ticket.

![Condition's creation of item](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/O5gTjeDhf0VNbyA7gt1P/condition_creation.png)

Debe hacer clic en **Siempre creado** para crear una o más condiciones.

### Campos personalizados

Es posible personalizar el contenido del elemento que se creará. De forma predeterminada, está seleccionado **autoconfig**. Esto incluirá todas las preguntas/respuestas en el Ticket que se creará.

![Custom content of item](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/IjblcId8VmAnoIffr3rg/custom_content_item.png)

Al hacer clic en `#` puede agregar respuestas para preguntas existentes o eliminarlas. También hay disponible una etiqueta **Formulario completo**: inserta el mismo bloque dinámico de preguntas/respuestas que **autoconfig**, por lo que puede combinarlo con su propio texto personalizado.

Hay un menú de formato disponible para mejorar la visualización del resultado.

### Seguimiento / Tarea / Aprobación <a href="#followup-task-approval" id="followup-task-approval"></a>

Para cada elemento creado, puede agregar un seguimiento, una tarea o solicitar una aprobación

![Add a followup, task or approval](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/dWuJl2Ujq8J7NZmDYzS6/add_followup_task_validation.png)

Para **seguimiento** y **tarea**, puede:

* No indicar ninguno
* Elegir de la lista de plantillas
* Crear una nueva plantilla que luego pueda seleccionar

Para Aprobación, puede:

* No indicar una
* Agregar un actor específico (usuario, grupo o proveedor, se permite la selección múltiple)
* Responder a partir de preguntas específicas (se requiere una pregunta con un objeto de usuario en el formulario)

***

## Personalizado

Puede personalizar los diversos campos del elemento que se va a crear (propiedades, actores, niveles de servicio, elementos asociados).

### Propiedades

!!! warning
    Tenga en cuenta que si se implementan reglas de negocio para los tickets/cambios/problemas, cierta información podría modificarse.

#### Plantilla

Puede elegir una plantilla específica para implementar automáticamente ciertos elementos. Para obtener más información, vaya a [plantilla](https://glpi-user-documentation.readthedocs.io/fr/latest/modules/overview/templates.md#ticket-templates)

!!! warning
    Solo los elementos sin completar se incluirán a través de una plantilla. La plantilla nunca tiene prioridad sobre el llenado de campos.

#### Entidad

Elija una entidad específica en la que se debe crear el ticket. Una posible opción entre varias propuestas:

* **Activa en la entidad de quien llena el formulario**: utiliza la entidad en la que el usuario crea su ticket
* **Del formulario**: utiliza la entidad en la que se creó el formulario
* **Entidad específica**: selecciona manualmente la entidad deseada
* **Respuesta a una pregunta específica**: si se hace una pregunta con el objeto de entidad, los formularios usarán esa respuesta. Si no se hace tal pregunta o la respuesta queda vacía, los formularios usarán la opción
* **Respuesta a la última pregunta del elemento "Entidad"**: si se hacen varias preguntas sobre entidades, los formularios usarán la última pregunta de tipo de objeto de entidad. Si no se hace tal pregunta o la respuesta queda vacía, los formularios usarán la "entidad activa de quien llena el formulario". Las entidades ofrecidas en el formulario serán únicamente aquellas para las que el usuario esté autorizado

#### Tipo de solicitud

Permite seleccionar el tipo de ticket (incidente o solicitud):

* **De la plantilla**: si se selecciona una plantilla, los formularios utilizarán los tipos solicitados ingresados
* **Tipo de solicitud específico**: seleccione solicitud o incidente
* **Respuesta de una pregunta específica**: utiliza la respuesta a la pregunta relacionada con el tipo de solicitud. Si no existe ninguna pregunta o la respuesta queda vacía, los formularios usarán **incidente** de forma predeterminada.
* **Respuesta a la última pregunta sobre el "Tipo de solicitud"**: si se hacen varias preguntas sobre el tipo de solicitud, los formularios usarán la última pregunta. Si no existe ninguna pregunta o la respuesta queda vacía, los formularios usarán **incidente** de forma predeterminada.

#### Categoría ITIL

Le permite seleccionar una categoría específica:

* **Categoría específica**: elija una categoría que ya exista en la lista desplegable.
* **Respuesta de una categoría específica**: utiliza la respuesta a la pregunta referente a la categoría. Si no se hace ninguna pregunta o la respuesta queda vacía, la categoría no se completará.
* **Respuesta a la última pregunta desplegable de "Categoría ITIL"**: si se hacen varias preguntas de categoría ITIL, los formularios usarán la última pregunta. Si no existe ninguna pregunta o la respuesta queda vacía, la categoría no se ingresará.

#### Estado

Define el estado del ticket:

* **Predeterminado**: usar el comportamiento por defecto (**nuevo** si no hay un actor asignado, **en curso (asignado)** si se asigna un actor, **en curso (planificado)** si hay una tarea programada)
* **Cerrado**: el ticket se cerrará directamente

#### Origen de la solicitud

* **Desde la plantilla**: usar el origen específico de la plantilla. La plantilla usa el valor predeterminado especificado en **Configuración** > **General** > **Asistencia** > **Orígenes de solicitudes por defecto**
* **De una fuente específica**: seleccione una fuente de la lista desplegable

#### Urgencia

* **Desde la plantilla**: si se selecciona una plantilla, los formularios utilizarán la urgencia ingresada. Si no se ingresa ninguna emergencia, este campo permanecerá vacío
* **Urgencia específica**: seleccione la urgencia de la lista desplegable
* **Respuesta de una pregunta específica**: utiliza la respuesta a la pregunta referida a la urgencia. Si no se hace ninguna pregunta o la respuesta queda vacía, la emergencia no se ingresará
* **Respuesta a la última pregunta de "Urgencia"**: si se hacen varias preguntas de urgencia, los formularios utilizarán la última pregunta. Si no existe ninguna pregunta o la respuesta queda vacía, la urgencia no se ingresará

#### Ubicación

* **Desde la plantilla**: si se selecciona una plantilla, los formularios utilizarán la ubicación ingresada. Si no se ingresa ninguna ubicación, este campo permanecerá vacío
* **Ubicación específica**: seleccione la ubicación de la lista desplegable.
* **Respuesta de una pregunta específica**: utiliza la respuesta a la pregunta que se refiere a la ubicación. Si no se hace ninguna pregunta o la respuesta queda vacía, no se ingresará la ubicación.
* **Respuesta a la última pregunta desplegable de "Ubicación"**: si se hacen múltiples preguntas de ubicación, los formularios usarán la última pregunta. Si no existe ninguna pregunta o la respuesta queda vacía, no se ingresará la ubicación.

### Actores

#### Solicitantes / Observadores / Asignados <a href="#requesters-observers-assignees" id="requesters-observers-assignees"></a>

!!! tip
    Para cada tipo de actor, es posible combinar varios criterios haciendo clic en **+ Combinar con otra opción**

    <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/eLR39KqNOjuXSq7UNjwv/combine_options.png" alt="Combine option with another option" data-size="original">

* **Usuario que llenó el formulario**
* **Supervisor del usuario que llenó el formulario**: use la persona ingresada como supervisor en **Administración** > **Usuarios** > *Usuario* > **Supervisor** Si no se ingresa ningún supervisor, se aplicará la opción **Usuario que llenó el formulario**
* **Desde la plantilla**: si se selecciona una plantilla, los formularios usarán el usuario ingresado. Si no se ingresa ningún usuario, se aplicará la opción **Usuario que llenó el formulario**
* **Actores específicos**: seleccione usuario/grupo/proveedor en la lista desplegable. Se permite la selección múltiple
* **Respuesta de una pregunta específica**: use el actor de la pregunta que utiliza un objeto de usuarios. Si no se ingresa ningún usuario, se aplicará la opción **Usuario que completó el formulario**
* **Respuesta de la última pregunta de "Solicitantes"**: si se realizan múltiples preguntas sobre el usuario, los formularios utilizarán la última pregunta. Si no existe ninguna pregunta o la respuesta queda vacía, se aplicará la opción **Usuario que completó el formulario**
* **Usuario de la respuesta de objeto de GLPI**: esta opción se utiliza para recuperar el usuario asignado a un activo (campo **usuario** del activo). Por lo tanto, debe estar presente una pregunta de tipo *objeto GLPI* > *activo*
* **Técnico de la respuesta del objeto GLPI**: esta opción se utiliza para recuperar al técnico asignado a un activo (campo **técnico a cargo** del activo). Por lo tanto, debe estar presente una pregunta de tipo *objeto GLPI* > *activo*
* **Grupo de la respuesta del objeto GLPI**: esta opción se utiliza para recuperar el grupo asignado a un activo (campo **grupo** del activo). Por lo tanto, debe estar presente una pregunta de tipo *objeto GLPI* > *activo*
* **Respuesta del grupo técnico del objeto de GLPI**: esta opción se utiliza para recuperar el(los) grupo(s) de técnicos asignados a un activo (campo **grupo a cargo del activo**). Por lo tanto, debe estar presente una pregunta de tipo *objeto GLPI* > *activo*. Si hay varios grupos presentes en el campo, todos se asignarán al ticket

### Niveles de servicio

#### `TTO` / `TTR` / TTO interno / TTR interno <a href="#tto-ttr-internal-tto-internal-ttr" id="tto-ttr-internal-tto-internal-ttr"></a>

* **Desde la plantilla**: si se selecciona una plantilla, los formularios utilizarán el SLA ingresado. Si no se ingresa ningún SLA, este campo permanecerá vacío
* **Ubicación específica**: seleccione el SLA de la lista desplegable

### Elementos asociados

Los elementos incluyen:

* Computadoras
* Bases de datos
* Gabinetes
* Monitores
* Dispositivos de red
* Periféricos
* Teléfonos
* Impresoras
* Rack
* Salas de servidores
* Software

**Posibles opciones**:

* **Elementos específicos**: seleccione el elemento de la lista desplegable.
* **Responder a partir de preguntas específicas**: use el elemento de la pregunta que utiliza un objeto de elemento. Si no se ingresa ningún elemento, el elemento no se ingresará
* **Responder a partir de la última pregunta de elemento de activo**: si se hacen varias preguntas sobre el elemento, los formularios usarán la última pregunta. Si no existe ninguna pregunta o la respuesta queda vacía, el elemento no se ingresará
* **Todas las respuestas de "Elemento" válidas**: incluye todos los elementos válidos ingresados

***

## Traducciones de formularios

Puede traducir sus formularios. La visualización del formulario en otro idioma se basa en el idioma establecido en las preferencias del usuario.

Cuando hace clic en **+Add language**, puede seleccionar el idioma al que desea traducir su formulario.

![Add a a new translation](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/3Ls22u5njjCxhh17kgan/add_translation.png)

Cada campo se muestra en el idioma en el que se creó el formulario, junto con otro campo de traducción.

![Update the translation](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/MQCYCMvYkuYatTdAMJcd/translated_form.png)

Una barra de progreso le muestra el avance de la traducción del formulario

![Progress of the form translation](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/vX9CsjkFQAfPgTQd2K3g/translation_progress.png)

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña. Estos documentos solo son visibles para los administradores de formularios y no están implementados en el formulario en sí.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Importación / Exportación <a href="#import-export" id="import-export"></a>

Formularios permite exportar e importar formularios entre instancias de GLPI.

!!! warning
    Esta función está diseñada para permitir que los administradores desarrollen formularios en un entorno de pruebas y los copien en un entorno de producción.

### Exportación

Para exportar formularios, debe utilizar las acciones masivas

![Export forms](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f2ce402eedc8816bf3b2cf57b974b37704e590c9%2Fexport_forms%20\(1\).png?alt=media)

### Importación

Para importar formularios, debes hacer clic en **Import Forms** en la parte superior de la pantalla

![Import forms](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-eff68a515fa9e90b2f21d1e9c3670b1d4231ca64%2Fimport_forms%20\(1\).png?alt=media)

Si tu importación es correcta, puedes hacer clic en importar

![Import correct](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/3Lzx076Y4wogcQWGOMrh/import_ok.png)

#### Comportamiento de importación

Forms permite la conciliación de campos. Si falta alguna información (entidad, usuario, grupo, etc.) en la instancia donde se importa el formulario, Forms te ofrecerá seleccionar un valor existente diferente o crear un valor nuevo para cada campo en conflicto. Haz clic en "Resolver problemas" para mostrar los conflictos.

![Preview after incorrect import](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/fwFVwr8eICJ8bOT64Uxt/preview_import.png)

1. muestra el campo encontrado durante la importación
2. el valor con el que deseas reemplazarlo

![Form reconciliation](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/6Tbe8I2pBhejXqzFzBjG/reconciliation.png)


---