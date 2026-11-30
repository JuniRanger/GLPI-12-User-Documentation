> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tickets/ticketlifecycle.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Ciclo de vida del Ticket

El ciclo de vida del Ticket se define a nivel de *perfil* en una [matriz de ciclo de vida](https://help.glpi-project.org/glpi-12/administration/profiles/lifecyclematrix.md). Por lo tanto, para mostrar un ciclo de vida y modificarlo, se hace en el formulario de gestión de perfiles (menú **Administración > Perfiles**).

## Tipos de Ticket

Los tickets de GLPI son incidentes o solicitudes, y este tipo se almacena en el campo *Tipo* del ticket. Este campo de tipo permite realizar acciones basadas en el tipo de ticket (consulte las [reglas de negocio para la modificación y asignación de tickets](broken://pages/dwib6SyJRK40nqz06qvy), las [plantillas de tickets](https://help.glpi-project.org/glpi-12/setup/notifications/templates.md) y la [gestión de problemas](https://help.glpi-project.org/glpi-12/assistance/problems.md)) y personalizar la lista de categorías disponibles.

## Estado

ITIL define un estándar para el ciclo de vida del estado de los tickets. Este ciclo de vida de estado se implementa en GLPI definiendo los siguientes estados:

* Nuevo
* Aprobación
* En curso (asignado)
* En curso (planificado)
* Pendiente
* Resuelto
* Cerrado

Estos estados no se pueden parametrizar ni modificar.

!!! info
    Por lo tanto, es posible ocultar algunos estados según el perfil (consulte la [Matriz de ciclo de vida](https://help.glpi-project.org/glpi-12/administration/profiles/lifecyclematrix.md)).

Para profundizar en la gestión de estados, consulte las [plantillas de ticket](https://help.glpi-project.org/glpi-12/setup/notifications/templates.md) y las [reglas de negocio para la modificación y asignación de tickets](broken://pages/dwib6SyJRK40nqz06qvy).

## Programación

La programación de tickets se realiza de acuerdo con los datos proporcionados por el solicitante y el técnico:

* El solicitante define la urgencia
* El técnico evalúa el impacto

La prioridad resulta de estos dos valores. Se calcula automáticamente utilizando una matriz y proporciona la verdadera importancia del ticket.

!!! info
    Para profundizar en la configuración de esta matriz, consulte [Definir la matriz de cálculo para la prioridad](https://help.glpi-project.org/glpi-12/assistance/prioritymatrix.md).

## Reglas de gestión

El estado del ticket sigue el siguiente proceso:

* Al crearse, el ticket tiene el estado **Nuevo;**
* Cuando un técnico asigna el procesamiento del ticket a un grupo, a un técnico o a un proveedor, el ticket pasa al estado **En proceso (asignado);**
* Cuando se agrega una nueva tarea al ticket y está programada, el estado del ticket pasa a ser **En proceso (planificado);**
* Cuando se encuentra una solución para el ticket, su estado pasa a ser **Resuelto;**
* Por último, cuando el solicitante o el redactor valida la solución propuesta, el estado del ticket es **Cerrado;**

!!! info

    * El técnico puede cambiar el estado del ticket en cualquier momento, en particular para poner el ticket en **Pendiente** (también es posible configurar [motivos de pendiente](https://help.glpi-project.org/glpi-12/assistance/tabs/pending-reason.md)). Siguiendo las recomendaciones de ITIL, un ticket debe ponerse como **Pendiente** únicamente por el solicitante, por ejemplo, si la solicitud no está completa o si el solicitante no está disponible para una intervención
    * El solicitante puede eliminar el ticket siempre que el estado del ticket sea **Nuevo** y no se haya realizado ninguna acción en el ticket


---