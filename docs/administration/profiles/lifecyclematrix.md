> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/profiles/lifecyclematrix.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Matriz de ciclo de vida

Dado que cada perfil tiene su propia matriz de ciclo de vida, es posible precisar qué perfil podrá realizar qué acción.

La matriz de ciclo de vida controla los cambios de estado de los objetos, lo que implica que puede bloquear algunas acciones. Si un estado no está activado, no estará presente en la lista de estados del objeto.

## Matriz de ciclo de vida de Ticket

Consulte [Reglas de gestión de Ticket](https://help.glpi-project.org/glpi-12/assistance/tickets/ticketmanagement.md).

![The life cycle matrix of a ticket (standard interface)](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/pWCk6pMRIpkEmngVxGxv/ticket_cycle_status.png)

En el ejemplo anterior, un ticket `New` nunca se establecerá en `Waiting`, ya que este estado no se propone en el ticket.

Además, un solicitante no tendrá acceso al formulario de validación de la solución, porque un ticket resuelto cuya solución ha sido aprobada pasa a estar cerrado, lo cual no está autorizado por el ejemplo.

![The life cycle matrix of a ticket (simplified interface)](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/oyAPutG5kVKYkP2j3SZ8/ticket_cycle_status.self_servicepng.png)

Para la interfaz simplificada, el ciclo de vida del ticket permite definir si el usuario puede cerrar un ticket (solución aprobada) y si el usuario puede reabrirlo incluso si está cerrado.

## Matriz de ciclo de vida de Problema

Consulte [Reglas de gestión de Ticket](https://help.glpi-project.org/glpi-12/assistance/problems.md).

![The life cycle matrix of a problem](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Gxl72Dn33NIWzECnbZMu/problem_cycle_status.png)

En el ejemplo anterior, un problema `New` nunca se establecerá directamente en el estado `Solved`, ya que este estado no se propone en el problema.

## Matriz de ciclo de vida de Cambio

Consulte [Reglas de gestión de Ticket](https://help.glpi-project.org/glpi-12/assistance/changes.md).

![The life cycle matrix of a change](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/gt89PyOCYFQqfnHxkq7W/change_cycle_status.png)

En el ejemplo anterior, un cambio `New` nunca será `Accepted` antes de que su estado se establezca en `Evaluation` o `Validation`, ya que este estado no se propone en el cambio.


---