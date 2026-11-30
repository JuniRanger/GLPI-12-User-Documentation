> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tabs/pending-reason.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Motivo de espera

Un motivo de espera le permite poner un ticket en pausa, enviar recordatorios automáticos y resolver el ticket si no ha recibido respuesta. Todas estas acciones están sujetas a condiciones:

* el intervalo entre seguimientos automáticos;
* el número de seguimientos antes de la resolución;
* la configuración de una plantilla de seguimiento;
* la implementación de una plantilla de solución.

## Crear un motivo de espera

* Vaya a **`setup`** > **`dropdowns`** e ingrese **`pending reasons`** en el cuadro de búsqueda
* Haz clic en **`+ Add`**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/14H6c7GTH9qevosgJ4qR/add_pending_reason.png" alt=""><figcaption><p>Ver motivo pendiente</p></figcaption></figure>

* **Nombre**: nombre del motivo pendiente (aparece en la lista desplegable);
* **Comentarios**: opcional, nota interna;
* **Motivo pendiente predeterminado**: establece el motivo pendiente predeterminado**;**
* **Pendiente por defecto**: define si se preseleccionará cuando se active el motivo de pendiente;
* **Calendario**: seleccione un calendario para que los recordatorios se envíen en concordancia con las horas de trabajo de la empresa;
* **Frecuencia de seguimiento / solución automática**: desactive o seleccione la [frecuencia ](#user-content-fn-1)[^1]deseada (cada
* **Plantilla de seguimiento**: seleccione o agregue una plantilla de [seguimiento ](https://help.glpi-project.org/glpi-12/assistance/tabs/followup.md);
* **Seguimientos antes de la resolución automática**: desactive o elija el [número de seguimientos](#user-content-fn-2)[^2] antes del cierre;
* **Plantilla de solución**: seleccione o agregue una plantilla de [solución ](https://help.glpi-project.org/glpi-12/assistance/tabs/solution.md);

## Aplicar un motivo de pendiente

* Para aplicar un motivo de espera, abra el ticket correspondiente;
* Haz clic en respuesta/tarea/solución;
* Actívala usando el botón en la parte inferior de la respuesta/tarea/solución;

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/zCjkFQA8B14OLkN3wWlA/activate_pending_reason.png" alt=""><figcaption><p>Aplicar motivo pendiente</p></figcaption></figure>

* Selecciona una plantilla o ingresa manualmente la información que necesitas.
* Luego haz clic en **`+ Add`**

!!! tip
    Después de que el usuario haya respondido al último seguimiento, se cancela el motivo de espera. Si es necesario, deberá aplicarse durante el siguiente seguimiento.

{% hint style="warning" icon="bell" %}
Para que se envíen sus seguimientos, debe habilitar la [notificación](https://help.glpi-project.org/glpi-12/setup/notifications.md) **Automated reminder**, desde el menú **`Setup`** > **`Notifications`**.
{% endhint %}

[^1]: * Todos los días
    * Cada dos días
    * Cada tres días
    * Cada cuatro días
    * Cada cinco días
    * Cada seis días
    * Cada semana
    * Cada dos semanas
    * Cada tres semanas
    * Cada cuatro semanas

[^2]: * Sin seguimiento
    * Después de un seguimiento
    * Después de dos seguimientos
    * Después de tres seguimientos


---