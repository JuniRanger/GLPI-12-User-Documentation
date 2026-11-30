# Notificaciones

GLPI tiene una función de notificación que le permite enviar mensajes después de un evento en la aplicación, a los usuarios a través de correo electrónico, notificaciones del navegador y otros métodos (que se pueden ampliar mediante complementos).

GLPI viene con definiciones de notificaciones predefinidas, y se pueden utilizar de inmediato después de habilitar las notificaciones.

Para hacer esto, debe activar **Habilitar seguimiento** opción, luego **Habilitar el seguimiento por correo electrónico** o **Seguimiento en el navegador desde el navegador** para mostrar el menú de configuración:

[](Definiciones../../setup/notifications/definitions.md)* 
[](Plantillas../../setup/notifications/templates.md)* 
[](Ejemplo de plantilla../../setup/notifications/template_example.md)* 
[](Notificaciones por correo electrónico../../setup/notifications/email_notifications.md)* 
[](Opciones de alarma../../setup/notifications/alarm_options.md)* 

!!! info
    Las notificaciones funcionan de la siguiente manera:*p. ej.: notificación de creación de ticket por correo electrónico*):

    1. El ticket se crea en GLPI.
    2. GLPI busca notificaciones de la "**creación de ticket**" evento en la entidad del ticket (de lo contrario, en las entidades padre).
    3. GLPI crea la lista de destinatarios según la configuración.
    4. Para cada destinatario, GLPI genera el correo electrónico en el idioma del usuario si existe una traducción, de lo contrario, se utiliza el "**Traducción predeterminada**".
    `queuednotification`Los correos electrónicos se colocan en 5. Administración > Cola de notificaciones** esperando a ser enviado por la tarea automática **.

!!! warning
    Cuando se agregan nuevas notificaciones a GLPI a través de una actualización, se habilitan por defecto.


---