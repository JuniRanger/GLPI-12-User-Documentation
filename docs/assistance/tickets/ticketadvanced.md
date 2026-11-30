> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tickets/ticketadvanced.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Para ir más lejos

## Categorías de Ticket

Las categorías de Ticket se utilizan para clasificar y organizar los tickets según su naturaleza o tipo de solicitud. Son esenciales para estructurar el soporte y facilitar el procesamiento, la asignación y las estadísticas.

<a href="https://help.glpi-project.org/glpi-12/setup/dropdowns/categories.md" class="button secondary">Ir a Categorías</a>

## Plantillas de Ticket

Utilizando plantillas de ticket, es posible personalizar el formulario de creación de tickets ocultando, predefiniendo o haciendo obligatorios algunos campos.

<a href="broken://pages/urokXpwsBqN6OGeviODc#ticket-templates" class="button secondary">Ir a Plantillas de ticket</a>

## Receptor

Las herramientas externas pueden interactuar con el módulo de asistencia utilizando recolectores de correo.

El correo electrónico se utiliza para crear tickets y añadir seguimiento a los tickets existentes. Una tarea interna de GLPI se conectará a un buzón y obtendrá los mensajes.

!!! info
    La solución o cierre de un ticket no están disponibles a través de los recolectores.

Un mensaje de correo electrónico pasará por los siguientes pasos:

* Buzón de correo;
* Recolector, configurado usando [Configurar recolectores](https://help.glpi-project.org/glpi-12/setup/collectors.md);
* Reglas, ver [Asignar un ticket abierto por correo a una entidad](#collectors_rules)
* Reglas de negocio, ver [Reglas de negocio para tickets](broken://pages/dwib6SyJRK40nqz06qvy)
* El ticket es creado

Una respuesta a un correo proveniente de GLPI pasará por los siguientes pasos:

* Buzón de correo;
* Collector ;
* Creación de un seguimiento para el ticket en cuestión.

<a href="https://help.glpi-project.org/glpi-12/setup/collectors.md" class="button secondary">Configurar receptor</a>

## Costos adjuntos

Deduce los costos relacionados con el ticket para mantenerse dentro del presupuesto asignado.

<a href="https://help.glpi-project.org/glpi-12/assistance/tickets/ticketmanagement.md#costs" class="button secondary">Administrar costos</a>

## Enlaces entre tickets

Es posible definir enlaces entre tickets o marcar tickets como duplicados.

<a href="https://help.glpi-project.org/glpi-12/assistance/tickets/ticketmanagement.md#linked-assistance-objects" class="button secondary">Enlaces entre tickets</a>

## Tiempo de procesamiento

Los retrasos en la resolución de incidentes o el [SLA ](#user-content-fn-1)[^1]se pueden configurar.

<a href="broken://pages/zstGmhQ6wGnRG7Dtfq24" class="button secondary">Configurar sus SLA</a>

## Reglas de negocio

Se pueden definir Reglas de negocio para modificar y asignar tickets.

<a href="https://help.glpi-project.org/glpi-12/administration/rules.md" class="button secondary">Configurar Reglas de negocio para los tickets</a>

## Cierre administrativo

El cierre administrativo cambia el estado de un ticket de *Resuelto* a *Cerrado*.

Las mejores prácticas de ITIL recomiendan una validación de la solución por parte del solicitante del ticket, quien valida que la respuesta proporcionada por el técnico corresponde a la demanda. Sin embargo, si el solicitante no realiza esta validación, es posible parametrizar un cierre administrativo después de un retraso que se puede configurar a nivel de Entidad (consulte la [pestaña Asistencia](https://help.glpi-project.org/glpi-12/administration/entities.md)). Si este retraso se establece en cero, el ticket se cierra automáticamente.

## Satisfacción

Puede enviar encuestas de satisfacción para medir los niveles de satisfacción de sus usuarios. Estas encuestas se pueden analizar posteriormente utilizando estadísticas.

<a href="https://help.glpi-project.org/glpi-12/assistance/tabs/satisfaction-survey.md" class="button secondary">Configurar encuesta de satisfacción</a>

[^1]: Acuerdo de nivel de servicio


---