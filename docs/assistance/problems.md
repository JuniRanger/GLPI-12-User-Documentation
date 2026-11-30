> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/problems.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Problema / Problemas

Un Problema es la causa de incidentes potenciales y, una vez identificado, se puede gestionar en GLPI.

La creación de un objeto de Problema se puede realizar desde el formulario de Ticket, en la pestaña *Problema*, o directamente desde el menú *Asistencia > Problemas*.

El formulario de creación de Problemas es muy similar al formulario de creación de Ticket y comparte con él muchos conceptos: `Requester`, `Watcher`, `Assigned to`, `Status`, `Urgency`, `Impact`, `Priority`, `Category`.

Para obtener más información, consulte [Gestionar tickets](https://help.glpi-project.org/glpi-12/assistance/tickets/ticketmanagement.md).

!!! tip
    Al igual que con un ticket, puede crear [seguimientos](https://help.glpi-project.org/glpi-12/assistance/tabs/followup.md), [tareas](https://help.glpi-project.org/glpi-12/assistance/tabs/task.md), agregar una [solución](https://help.glpi-project.org/glpi-12/assistance/tabs/solution.md) o [documentos](https://help.glpi-project.org/glpi-12/management/documents.md).

!!! info
    Verifica qué significa: Desde la lista de tickets, se puede asociar una solución alternativa a los tickets vinculados sin resolver el Problema. Depuis la liste des tickets, une solution de contournement peut être associé massivement aux tickets liés sans pour autant résoudre le problème.

Los Problemas usan sus propias notificaciones, consulta la [configuración de los seguimientos por correo electrónico](https://help.glpi-project.org/glpi-12/setup/notifications/email_notifications.md).

Estadísticas similares a las de los tickets están disponibles para los Problemas, consulta [Visualización de estadísticas](https://help.glpi-project.org/glpi-12/assistance/statistics.md).

***

## Análisis

Esta pestaña contiene el análisis del Problema.

Consiste en 3 apartados:

* Impactos
* Causas
* Síntomas

![View analysis](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/6k7i3fJkSgjQvGyOj0z6/analysis-view.png)

***

## Estadísticas

Hay estadísticas disponibles para los Problemas similares a las de los tickets.

<a href="https://help.glpi-project.org/glpi-12/assistance/statistics.md" class="button secondary">Ir a Estadísticas</a>

***

## Tickets

Enumera todos los tickets vinculados al Problema. Puedes agregar un nuevo ticket o vincular uno existente.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets.md" class="button secondary">Ir a Tickets</a>

***

## Cambios

Esta pestaña permite mostrar los cambios asociados con el problema y agregar nuevos cambios.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a cambios</a>

***

## Costos

El costo representa el impacto financiero del problema encontrado. Puede ser humano, material o fijo.

!!! warning
    No se puede agregar un costo una vez que el problema se ha cerrado o resuelto.

<a href="https://help.glpi-project.org/glpi-12/tabs/cost.md" class="button secondary">Ir a Costos</a>

***

## Proyectos

Puede adjuntar o agregar uno o más proyectos a su problema.

<a href="https://help.glpi-project.org/glpi-12/tabs/projects.md" class="button secondary">Ir a Proyectos</a>

***

## Elementos

Esta pestaña permite adjuntar un elemento al problema eligiendo el tipo y el elemento seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>

***

## Análisis de impacto

El análisis de impacto le permite visualizar el impacto de las fallas en toda una infraestructura.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir al análisis de impacto</a>

***

## Notas

La pestaña *Notas* proporciona un campo de texto libre para almacenar información adicional. Las notas se muestran en el orden de su creación. También puede agregar un documento.

<a href="https://help.glpi-project.org/glpi-12/tabs/notes.md" class="button secondary">Ir a Notas</a>

***

## Base de conocimiento

Puede vincular un artículo de la base de conocimiento.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los menús desplegables u objetos con una relación de padre/hijo, la modificación de un elemento hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todos*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---