> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tickets/ticketmanagement.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Administrar tickets

## Administrar tickets siguiendo las recomendaciones de ITIL

El módulo de asistencia de GLPI cumple con la guía de mejores prácticas de ITIL para la gestión de incidentes y solicitudes; por lo tanto, integra nociones como impacto, urgencia del ticket, matriz de cálculo de prioridad y estandarización de estados. A pesar de que GLPI cumple con ITIL, no es obligatorio seguir estas mejores prácticas y se otorga libertad para implementar una gestión de incidentes que se adapte mejor a las necesidades de la organización.

Hay estadísticas disponibles para los tickets, consulte [Mostrar estadísticas](https://help.glpi-project.org/glpi-12/assistance/statistics.md).

## Descripción de campos específicos

### Descripción del ticket

* **Título**: si el usuario no define ningún título al crear el ticket, se utilizarán los primeros 70 caracteres de la descripción para definir el título del ticket;
* **Descripción**: obligatoria, por la razón anterior;
* **Creado**: el solicitante del ticket, así como la fecha y la hora;
* **Última actualización**: el nombre, la fecha y la hora de la última actualización realizada en el ticket;

### Ticket

* **Fecha de apertura**: fecha de creación del ticket;
* **Tipo**: define si es un requerimiento o un incidente;
* **Categoría**: permite clasificar el requerimiento o incidente según su naturaleza, estando una categoría asociada a un solo tipo;
* **Estado**: estado atribuido manualmente por el técnico o dinámicamente mediante acciones realizadas, consulte [Reglas de gestión](https://help.glpi-project.org/glpi-12/assistance/tickets/ticketlifecycle.md) y [matriz de ciclo de vida](https://help.glpi-project.org/glpi-12/administration/profiles/lifecyclematrix.md);
* **Aprobación**: por defecto el ticket es *No sujeto a aprobación*;
* **Origen del requerimiento**: indica el canal utilizado para crear el ticket, consulte [Configurar menú desplegable](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assistance/tickets/broken-reference/README.md);
* **Urgencia**: importancia dada al ticket por el solicitante;
* **Impacto**: importancia dada por el técnico;
* **Prioridad**: importancia del ticket calculada automáticamente a partir del impacto y la urgencia definidos utilizando una matriz de cálculo predefinida, consulte [matriz de ciclo de vida](https://help.glpi-project.org/glpi-12/administration/profiles/lifecyclematrix.md);

### Actores

* **Actor**: los actores implicados (solicitante, supervisor, asignado a) se referencian en el ticket, lo que permite que sean notificados durante el ciclo de vida del ticket, consulte [Definición de actores y roles](https://help.glpi-project.org/glpi-12/assistance/actors.md).

Si el seguimiento por correo electrónico está habilitado (consulte [Gestión de notificaciones](https://help.glpi-project.org/glpi-12/setup/notifications/email_notifications.md)), se muestra la información correspondiente para el usuario o proveedor: Seguimiento por correo electrónico (Sí/No) y Dirección de correo electrónico.\
La dirección de correo electrónico se completa automáticamente con la especificada en el formulario de usuario o proveedor.\
Si no se especifica ninguna dirección allí, es posible ingresar una manualmente en el campo provisto para este fin.

Cuando se utiliza GLPI con múltiples Entidades y se cuenta con técnicos con autorizaciones para varias Entidades, no es necesario cambiar la Entidad actual para declarar un nuevo Incidente dentro de una Entidad. La Entidad a la que se asignará el ticket se determina de la siguiente manera:

:arrow\_right: El técnico selecciona al solicitante y GLPI busca las Entidades para las cuales este solicitante tiene autorizaciones;

:arrow\_right: Si hay una sola Entidad, se actualiza el formulario de creación de tickets y el ticket se declarará en esta Entidad;

:arrow\_right: Si hay varias Entidades, una lista desplegable permite seleccionar la Entidad a la que se asignará el ticket.

### Elemento

* **Activos**: lista de activos asociados a este ticket (computadora, monitor, etc.)

### Niveles de servicio

* [**TTO*](#user-content-fn-1)[^1]: Fecha en la que el ticket debe ser asignado;
* [**TTR*](#user-content-fn-2)[^2]: fecha en la que el ticket debe ser resuelto;
* **Interno** [**TTO**](#user-content-fn-1)[^1] y **Interno** [**TTR**](#user-content-fn-2)[^2]

Estas fechas permiten limitar en el tiempo un incidente o una solicitud de servicio. También se puede asociar un [**SLA** ](#user-content-fn-3)[^3]al ticket; en este caso, se muestran el SLA y el siguiente nivel de escalamiento.

<a href="broken://pages/zstGmhQ6wGnRG7Dtfq24" class="button secondary">Configurar SLAs</a>

### Objetos de asistencia vinculados

**Tickets vinculados**: define un vínculo entre tickets, siendo este vínculo de cuatro tipos:

* **Vinculado a**: solo tiene un valor administrativo. Permite ver todos los tickets con un problema similar.
* **Duplica a**: este es el único estado que permite cerrar todos los tickets al mismo tiempo. Si uno de los tickets se cierra, todos los duplicados también se cerrarán.
* **Hijo de**: solo tiene un valor administrativo. Este ticket depende de un ticket padre. Este ticket debe cerrarse antes que el padre para garantizar el procedimiento correcto de toda la cadena de cierre (todos los hijos se cierran primero antes de cerrar el padre).
* **Padre de**: solo tiene un valor administrativo. Este ticket es el padre de uno o más hijos. Debe cerrarse después de que todos los hijos hayan sido cerrados.

***

## Posibles acciones

### Seguimiento

El seguimiento es la recopilación de información, comentarios y acciones que documentan el progreso de una solicitud o incidente. Facilita la comunicación entre el solicitante y los técnicos y permite la trazabilidad de los intercambios.

<a href="https://help.glpi-project.org/glpi-12/assistance/tabs/followup.md" class="button secondary">Ir al seguimiento</a>

***

### Aprobación

Las aprobaciones permiten enviar un ticket a personas o grupos para su aprobación. También puede crear etapas de aprobación para transferir automáticamente el ticket de un departamento a otro a medida que avanza en el proceso de aprobación.

<a href="https://help.glpi-project.org/glpi-12/assistance/tabs/approvals.md" class="button secondary">Ir a Aprobación</a>

***

### Tareas

Una tarea es una acción que corresponde a una intervención técnica relacionada con el ticket.

<a href="https://help.glpi-project.org/glpi-12/assistance/tabs/task.md" class="button secondary">Ir a tarea</a>

***

### Motivo pendiente

El motivo pendiente le permite poner un ticket en pausa y realizar acciones en una fecha posterior. Por ejemplo, cerrar el ticket después de tres recordatorios sin éxito.

<a href="https://help.glpi-project.org/glpi-12/assistance/tabs/pending-reason.md" class="button secondary">Ir a Motivo pendiente</a>

***

### Solución

La solución permite la resolución de un ticket por parte de un técnico y la aprobación de la solución por parte del solicitante.

<a href="https://help.glpi-project.org/glpi-12/assistance/tabs/solution.md" class="button secondary">Ir a Solución</a>

***

## Las diferentes pestañas

### Procesamiento de ticket

Esta pestaña muestra los intercambios entre el solicitante y el personal a cargo del ticket; permite agregar información sobre el ticket, como la llamada del solicitante, el ticket en espera de la disponibilidad del solicitante...

Esta pestaña es la pestaña predeterminada al consultar un ticket, excepto cuando el ticket está en espera de aprobación.

Para agregar un seguimiento, haga clic en **Seguimiento** e ingrese una descripción.

Es posible elegir la fuente del seguimiento, consulte [Configurar desplegables](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assistance/tickets/broken-reference/README.md).

Un seguimiento puede ser público o privado. Un seguimiento privado solo es visible para los usuarios de GLPI que tengan la autorización `See all followup and tasks`. Permite, por ejemplo, tener un intercambio entre técnicos que no sea visible para el solicitante.

Agregar, modificar y eliminar un seguimiento está sujeto a las autorizaciones definidas en el perfil, consulte [Administrar perfiles de usuario](https://help.glpi-project.org/glpi-12/administration/profiles/profiles.md).

***

### Estadísticas

Las estadísticas brindan información sobre el procesamiento de tickets, como el cumplimiento de SLA, el tiempo de procesamiento, el tiempo de espera, etc.

<a href="https://help.glpi-project.org/glpi-12/assistance/tabs/statistics.md" class="button secondary">Ir a Estadísticas</a>

***

### Aprobaciones

Aprobaciones de tickets por usuario, por grupo o por usuarios específicos dentro de un grupo.

<a href="https://help.glpi-project.org/glpi-12/assistance/tabs/approvals.md" class="button secondary">Ir a Aprobaciones</a>

***

### Base de conocimiento

La pestaña Base de conocimiento le permite vincular un artículo a un ticket, lo que facilita encontrar la solución relacionada con el ticket más rápidamente para futuros casos del mismo tipo.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

### Activos

Activos permite asociar varios activos al ticket.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Activos</a>

***

### Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura, mostrando las dependencias e impactos en caso de que ocurra el elemento. Este se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir al análisis de impacto</a>

***

### Costos

Administre lo relacionado con el ticket.

<a href="https://help.glpi-project.org/glpi-12/tabs/cost.md" class="button secondary">Ir a Costos</a>

***

### Proyectos

La pestaña Proyectos le permite agregar un proyecto existente al ticket.

<a href="https://help.glpi-project.org/glpi-12/tabs/projects.md" class="button secondary">Ir a Proyectos</a>

***

### Tareas de proyecto

Las tareas de proyecto le permiten agregar una o más tareas específicas relacionadas con uno o más proyectos.

<a href="https://help.glpi-project.org/glpi-12/assistance/tabs/project-tasks.md" class="button secondary">Ir a Tareas de proyecto</a>

***

### Cambios

Cambios permite agregar y mostrar cambios asociados con el ticket.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

### Problemas

Problemas permite mostrar y agregar problemas asociados al ticket, o crear un problema a partir de este ticket.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a Problemas</a>

***

### Contratos

Contratos le permite listar, agregar o eliminar contratos de sus tickets.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contratos</a>

***

### Historial

Muestra el historial del ticket.

<a href="https://help.glpi-project.org/glpi-12/tabs/historical.md" class="button secondary">Ir al Historial</a>

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***

[^1]: **Tiempo para asignación**

[^2]: **Tiempo para resolver**

[^3]: Acuerdo de nivel de servicio


---