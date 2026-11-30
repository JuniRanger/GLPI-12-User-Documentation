> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/prioritymatrix.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Matriz de cálculo de prioridad

Esta matriz es común a todos los elementos de la mesa de ayuda (ticket, problemas y cambios) y se puede parametrizar en la pestaña `Assistance` del menú **Configuración > General**.

Las mejores prácticas de ITIL separan la urgencia (tal como la define el usuario) del impacto del incidente (un usuario, un servicio, una funcionalidad...), el cual suele ser establecido por el técnico. Luego se utiliza una matriz para calcular la prioridad asociada al elemento de la mesa de ayuda (ticket, problema o cambio) en función tanto de la urgencia como del impacto. GLPI ofrece una matriz predeterminada predefinida que corresponde a los casos estándar.

Esta matriz predeterminada se puede modificar en la pestaña `Assistance` del menú **Configuración > General** (consulte [Configurar parámetros generales](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assistance/broken-reference/README.md)).

Sabiendo que el orden de procesamiento de los elementos por parte de los técnicos se basa en la prioridad, es posible seleccionar los diferentes niveles de urgencia, impacto o prioridades que se utilizarán en la mesa de ayuda y deshabilitar algunos de ellos. Esta acción permite facilitar la declaración de un incidente y su procesamiento. Para deshabilitar un nivel, este debe configurarse en `No`. El nivel Medio no se puede deshabilitar.

![Matrix of calculus for priority](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/PmMTqbeYiyztJYPQELJF/priority_matrix.png)

En el ejemplo anterior, el nivel de urgencia `Low` no se le propondrá al solicitante y el nivel de impacto `High` no se le propondrá al técnico.

!!! info
    La prioridad **Mayor** utilizada por los tickets no forma parte de la matriz. Este nivel es superior a cualquier otro y requiere el permiso para modificar la prioridad para poder asignarlo. Un incidente **Mayor** es un ticket cuyo procesamiento es de tan alta importancia que pasa por encima de cualquier otro ticket.


---