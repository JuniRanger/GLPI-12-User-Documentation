> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/mailqueue.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Cola de notificaciones

Todos los correos electrónicos de notificación pasan por una cola antes de su entrega real. Esto permite mantener un historial y una lista de los diversos correos electrónicos enviados.

Una acción automática (`queuedmail`) permite el envío de correos electrónicos pendientes (consulte [Configurar acciones automáticas](https://help.glpi-project.org/glpi-12/setup/crontasks.md)). Otra acción automática (`queuemailclean`) limpia la cola conservando únicamente los correos electrónicos recientes.

El retraso aplicado para el envío de notificaciones se puede definir a nivel de entidad, consulte [administración por entidad](https://help.glpi-project.org/glpi-12/administration/entities.md)). Esto permite, por ejemplo, en el caso de múltiples modificaciones rápidas de un objeto, enviar una sola notificación.

!!! warning
    el uso de la cola no funciona para un cambio, problema o ticket en sí, sino solo para un subobjeto. Por ejemplo, al cambiar el impacto de un ticket, el correo electrónico se enviará de inmediato; por otro lado, en caso de adición o modificación de un seguimiento, una tarea, una solicitud de validación... el correo electrónico se colocará en la cola.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/dhonVhOn5fk1ERzXOk69/queue_view.png" alt="images/mailqueue.png"><figcaption><p>Ejemplo de cola</p></figcaption></figure>

En el ejemplo anterior, el plazo límite para el envío de notificaciones por correo electrónico se ha establecido en 20 minutos en la configuración de la entidad; como consecuencia, la fecha de envío se fija 20 minutos después de la fecha de creación.

Una vez que se ha enviado la notificación, la cola se coloca en la papelera de reciclaje con la fecha de envío.

!!! info
    habrá tantas colas en la papelera de reciclaje como destinatarios, cada una con su propia fecha de envío.


---