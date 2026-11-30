> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/planning.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Planificaciones

La vista de planificación permite mostrar las tareas planeadas adjuntas a un ticket, un problema o un cambio, así como las notas planeadas o los elementos planeados de los complementos.

Este menú solo es visible si el perfil incluye la autorización `View planning`.

Se pueden seleccionar la fecha y la franja horaria. También está disponible un filtrado de los objetos que se incluirán en la planificación.

Hay cuatro vistas disponibles, según las autorizaciones del usuario:

* Vista personal: incluye solo los elementos del usuario conectado;
* Vista de grupo: incluye solo los elementos del grupo del usuario conectado, requiere la autorización *Ver la planificación de las personas del grupo*;
* Vista de usuarios: incluye la planificación de un usuario en particular, requiere la autorización *Ver todas las planificaciones*;
* Grupos: incluye la planificación de un grupo en particular, requiere la autorización *Ver todas las planificaciones*;

Esta información se puede exportar en dos formatos:

* Ical, para integrar la planificación en el calendario de una herramienta de terceros;
* Webcal, que permite suscribir un calendario de terceros a la planificación de GLPI.

!!! info

    * El acceso a las fuentes Ical y Webcal está protegido por una clave de seguridad integrada en la URL. Es posible regenerar esta clave en el menú `Preferences`. Consulte [Administrar preferencias](broken://pages/LOLrF1HdlNWsNH0Z0kPj).
    * La planificación del usuario se puede mostrar en la página de inicio si el perfil tiene la autorización *See my personal planning*. Sin embargo, no es posible agregar un elemento a una planificación desde esta interfaz; es obligatorio planificar una tarea o una nota para que la planificación se llene.