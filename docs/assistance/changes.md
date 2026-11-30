> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/changes.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Cambio

Un cambio es una modificación de la infraestructura del sistema de información.

Un cambio se puede crear ya sea desde un formulario de ticket o un formulario de problema, en la pestaña **Changes**, o desde el menú **`Assistance` > `Changes`**.

El formulario para crear un cambio es similar al formulario de creación de un Ticket y comparte con él muchos términos: *solicitante*, *observador*, *asignado a*, *estado*, *urgencia*, *impacto*, *prioridad*, *categoría*. Para obtener más información, consulte [Gestionar tickets](https://help.glpi-project.org/glpi-12/assistance/tickets/ticketmanagement.md). El proceso de validación también es el mismo que el de los tickets para permitir la validación preliminar del cambio (pestaña *Validaciones*).

Una vez que se crea el Cambio, es posible adjuntar tickets pero también elementos impactados (pestaña *Items*). Una fase de análisis (pestaña *Analysis*) consiste en describir los impactos y la lista de controles para implementar este cambio a través de un plan de despliegue, un plan de respaldo y una lista de verificación (pestaña *Plans*).

Al igual que los tickets, las tareas, los costos y la solución permiten realizar el seguimiento y resolver el Cambio. Para la gestión de cambios complejos, un Cambio se puede vincular con uno o varios proyectos, lo que permite una gestión más detallada ([Gestionar proyectos](https://help.glpi-project.org/glpi-12/tools/projects.md)).

Los Cambios utilizan sus propias notificaciones (consulte la [configuración del seguimiento por correo electrónico](https://help.glpi-project.org/glpi-12/setup/notifications/email_notifications.md)).

## Agregar un cambio

* Para agregar un nuevo cambio, haga clic en **+ Agregar** en la parte superior de la pantalla.
* Complete las distintas pestañas de su cambio para que sea lo más completo posible.

### Estado

Hay varios estados disponibles, incluidos algunos para fases de prueba, validación, calificación, etc.

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/mYZ7RlSfZ4AMqRRTXwIY/status_change.png" alt="Change status"></div>

## Eliminar un cambio

* Para eliminar un cambio, haga clic en el cambio correspondiente.
* Haga clic en enviar a la papelera en la parte inferior de la pantalla.

## Restaurar o eliminar permanentemente

* Para eliminar o restaurar un cambio, haga clic en la papelera (en la parte superior derecha de la pantalla).
* Seleccione el cambio correspondiente.
* Haga clic en **Acciones**
* Seleccione **Restaurar** o **Eliminar permanentemente**
* Haga clic en **Publicar**

![View changes analysis](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/pOcyyoRvzig7LApAMyUj/changes-delete.png)

!!! danger
    **Eliminar permanentemente** elimina definitivamente el cambio, no podrá recuperarlo.

***

## Las diferentes pestañas

### Análisis

Esta pestaña contiene:

* Impactos
* Lista de control para implementar el cambio.

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/i3sRrQ2FolldAEVOhOhU/changes-analysis.png" alt="View changes analysis"></div>

### Planes

Este plan contiene:

* Plan de implementación
* Plan de respaldo
* Lista de verificación

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/vMc7e1GYMhJeYtrrSZTF/changes-plans.png" alt="View changes plans"></div>

***

### Estadísticas

Las estadísticas están destinadas a proporcionar información, mostrando cuánto tiempo toma asumir, cerrar un Cambio, etc. Estadísticas similares a los ticket

<a href="https://help.glpi-project.org/glpi-12/assistance/statistics.md" class="button secondary">Ir a Estadísticas</a>

***

### Aprobaciones

La aprobación le permite enviar solicitudes a grupos y/o usuarios (o a ciertos usuarios dentro de un grupo) para obtener su validación del Cambio en cuestión. Puede ver Aprobaciones para obtener más información.

<a href="broken://pages/XbJJ4Ldsed94CRaPDZjy" class="button secondary">Ir a Aprobaciones</a>

***

### Costo

Los costos se pueden vincular al presupuesto para estimar si un gasto se ajustará al presupuesto asignado.

<a href="https://help.glpi-project.org/glpi-12/tabs/cost.md" class="button secondary">Go to Costs</a>

***

### Projects

Esta pestaña permite adjuntar un proyecto al cambio y muestra los proyectos ya adjuntos.

<a href="https://help.glpi-project.org/glpi-12/tabs/projects.md" class="button secondary">Go to Projects</a>

***

### Problems

Los cambios pueden deberse a problemas. En esta pestaña, puede vincular un problema a su cambio.Tickets

<a href="https://help.glpi-project.org/glpi-12/tabs/projects.md" class="button secondary">Go to Problems</a>

***

### Changes

Es posible que se haya introducido un cambio a través de un ticket. En esta pestaña puede adjuntar los ticket(s) afectados por el cambio.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Go to Changes</a>

***

### Tickets

Enumera todos los ticket vinculados al problema. Puede agregar un nuevo ticket o vincular uno existente.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets.md" class="button secondary">Go to Tickets</a>

***

### Elementos

#### Vincular un dispositivo

Puede adjuntar cualquier elemento de la lista a continuación:

* Computadora
* Base de datos
* Dispositivo
* Gabinete
* Monitor
* Dispositivo de red
* Teléfono
* Impresora
* Rack
* Sala de servidores
* Software

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>

***

### Análisis de impacto

El análisis de impacto le permite crear diagramas de su infraestructura y ver el impacto de un Cambio en ella.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir a Análisis de impacto</a>

***

### Base de conocimiento

La pestaña *Base de conocimiento* se utiliza para mostrar o agregar artículos vinculados de la base de conocimiento.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

### Notas

La pestaña *Notas* proporciona un campo de texto libre para almacenar información adicional. Las notas se muestran en el orden de su creación. También puede agregar un documento.

<a href="https://help.glpi-project.org/glpi-12/tabs/notes.md" class="button secondary">Ir a Notas</a>

***

### Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que se cambió.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambio de Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

### Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todos*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---