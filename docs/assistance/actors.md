> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/actors.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Definición de actores y roles

Un servicio de asistencia suele definir los siguientes roles:

* **Solicitante**: usuario o grupo de usuarios conocidos por GLPI y afectados por el ticket;
* **Técnico**: el procesamiento del ticket es realizado por un técnico, por un grupo o por un proveedor;
* **Observador**: usuario que puede seguir un ticket pero sin modificarlo; el seguimiento se puede realizar desde la interfaz de GLPI o mediante la recepción de notificaciones.

La información visible y las posibles acciones son definidas por GLPI según el rol del usuario, el cual se define en el perfil del usuario:

* Los técnicos son los actores que tienen la información más completa sobre un ticket y las acciones más amplias posibles.
* El solicitante y el observador solo verán la información necesaria para cumplir con la solicitud.

Para varios usuarios o grupos, solo se define el primer usuario o grupo al crear el ticket; se agregan más actores posteriormente. Un usuario que no puede modificar actores pero que puede ver el ticket puede convertirse en observador.

Al asociar un nuevo actor a un ticket, se muestra el número de tickets asignados a este actor; esto facilita, por ejemplo, la distribución de tareas entre los técnicos.

!!! info

    * Para los usuarios que no son conocidos por GLPI, se puede asociar una dirección de correo electrónico a un ticket. La opción predeterminada para el solicitante y el observador (sin usuario seleccionado) permite agregar una dirección de correo electrónico en estos campos; para que esto esté disponible, las notificaciones deben estar activadas (consulte la [gestión de notificaciones](#configure_notifications)).
    * La atribución de roles se realiza en la gestión de autorizaciones del usuario (consulte [Atribuir autorizaciones a un usuario](broken://pages/1t9ENWF5ktLXnbDv6Y7g)).


---