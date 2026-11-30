[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/notifications/definitions.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Definiciones de notificaciones

Una definición de notificación en GLPI está compuesta por:

* Uno o más modelos de notificación

Los modelos se añaden para modos de notificación específicos. Esto permite utilizar un modelo para notificaciones por correo electrónico y otro para notificaciones en el navegador.

* Un conjunto de destinatarios

La lista de destinatarios podría incluir usuarios, grupos específicos, etc., o podría incluir destinatarios dinámicos como "Solicitante", que se reemplazaría por todos los usuarios listados como solicitantes en un Ticket, por ejemplo.

* Un tipo de elemento (Ej: Ticket).
* Un evento de un tipo específico (p. ej., Agregar).

***

## Notificación

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/O8JxdqN7iHcYt3a5RQNz/setup_notification.png" alt=""><figcaption></figcaption></figure>

Una notificación consta de un número determinado de campos específicos que deben completarse:

* **Nombre**: Nombre de la notificación.
* **Activo**: Permite desactivar temporalmente una notificación.
* **Tipo**Tipo de objeto de GLPI al que se refiere la notificación.
* **Modo de notificación**: El método de notificación (correo electrónico y navegador disponibles de forma predeterminada).
* **Evento**Indica el evento que desencadenará la acción, dependiendo del tipo de objeto.

***

## **Plantillas de notificación**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/wym3ODCylsX8HdrS2uEQ/template_notification.png" alt=""><figcaption></figcaption></figure>

Indica la notificación que se enviará para el tipo de objeto y el evento definidos previamente.

***

## **Destinatarios**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/uoxQTRyuNxMwbjg2IBLm/recipients_notifications.png" alt=""><figcaption></figcaption></figure>

Aquí es donde se define quién recibirá la notificación.

Se proponen ciertos actores de la aplicación y la lista varía según el tipo de objeto definido.

Esta lista incluye, entre otros:

* **Administrador**Persona cuyo correo electrónico ha sido definido en la configuración global de seguimiento de correo electrónico.
* **Administrador de entidad**: persona, para cada entidad, cuyo correo electrónico está definido en la configuración de correo electrónico de seguimiento de la entidad.
* **Solicitante**: La persona que aparece como solicitante en el ticket.
* **Técnico responsable del ticket**: Usuarios asignados al ticket.
* **Grupo XXX**: Todas las personas que tienen acceso a la entidad y que forman parte del grupo.
* **Grupo XXX sin supervisor**: Todos los miembros del grupo, excepto a la persona designada como responsable del grupo.
* **Grupo responsable del ticket**: Todos los miembros del grupo al que se asigna el ticket.
* **Grupo responsable del ticket sin supervisor**: Todos los miembros del grupo asignados al ticket, excepto por la persona designada como responsable del grupo.
* **Solicitando grupo**: Todos los miembros del grupo que se indica como el grupo solicitante del ticket.
* **Grupo de observadores**: Todos los miembros del grupo que se han identificado como el grupo de observadores del ticket.
* **Observador**: La persona que es responsable del seguimiento del ticket.
* **Perfil XXX** : Todas las personas que tienen acceso a la entidad y que tienen este perfil.
* **Autor**: persona que introduce la información.
* **Gerente técnico**: La persona designada como responsable del activo(s) relacionado(s) con el ticket.

***

### Filtrar

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/nbEbFK7X7xTNogIB7unN/filter.png" alt=""><figcaption></figcaption></figure>

Es posible crear una notificación y utilizar un filtro para definir las condiciones bajo las cuales se enviará. Por ejemplo, las notificaciones con la categoría "hardware" y un estado de urgencia de al menos "alto".