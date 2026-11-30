> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/recurrentticket.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Tickets recurrentes

Los tickets recurrentes le permiten programar la creación de tickets para eventos recurrentes. Por ejemplo:

* Abrir un ticket todos los lunes para verificar que la copia de seguridad del fin de semana se ejecutó correctamente
* Abrir un ticket el primer día del mes para realizar operaciones de inicialización

!!! tip
    Puede utilizar [plantillas](https://help.glpi-project.org/glpi-12/tabs/templates.md) para programar la apertura de tickets recurrentes.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/nIzvwcMaTDxCMJVPBpjo/add_recurrent_ticket.png" alt=""><figcaption></figcaption></figure>

!!! tip
    La apertura de tickets recurrentes se realiza mediante una acción automática llamada **`RecurrentItems`**; consulte [Configurar acciones automáticas](https://help.glpi-project.org/glpi-12/setup/crontasks.md).

## Los diferentes campos

* **Activo**: permite deshabilitar temporalmente la creación de ticket;
* **Plantilla de ticket**: modelo que se utilizará para la creación de ticket;
* **Fecha de inicio**: fecha de inicio para la creación de ticket, obligatoria;
* **Fecha de fin**: opcional, define la fecha de fin de la creación de ticket;
* **Periodicidad**: periodo de creación de ticket;
* **Creación preliminar**: tiempo para la creación anticipada de ticket;
* **Calendario** : permite limitar los días de creación de ticket;
* **Crear un ticket por cada elemento vinculado.**

!!! info
    Los Ticket solo se crearán si **`Active`** es **`Yes`** y si la fecha actual está entre **`Start date`** y **`End date`**.

## Las diferentes pestañas

### Información

Muestra la fecha y la hora de la próxima creación de Ticket.

***

### Historial

Enumera el historial del Ticket recurrente.

***

### Elementos

Puede agregar equipos a sus Ticket recurrentes. Si la opción Crear un ticket por elemento vinculado está habilitada, cada pieza de equipo tendrá su propio Ticket.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>


---