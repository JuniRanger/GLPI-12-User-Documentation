> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tickets/ticketopening.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Apertura de un ticket

Un solicitante que formule una necesidad puede utilizar varias herramientas:

* Rellenar un [formulario](https://help.glpi-project.org/glpi-12/administration/forms.md) en línea, siendo el solicitante conocido por GLPI o no;
* Pedir a un delegado del grupo que abra el ticket (consulte [Administrar grupos](https://help.glpi-project.org/glpi-12/administration/groups.md)).
  * En la **interfaz simplificada**, esto se evidencia mediante una opción que permite indicar si el ticket concierne al usuario solicitante u a otro usuario.
  * **En la interfaz estándar**, simplemente ingrese el nombre del usuario en el campo **`Actor`** > **`Requester`**.
* Contactar a un operador directamente o por teléfono, el operador abrirá el ticket;
* Enviar la demanda por correo, esta puede ser convertida en un ticket directamente por el receptor.

## Abrir un ticket en GLPI

Un ticket puede abrirse:

* A través de la interfaz de apertura de tickets anónimos, siendo esta interfaz accesible para todos los usuarios no autenticados si la configuración general de GLPI lo permite.
* A través de la interfaz gráfica:
  * interfaz simplificada: formulario ligero para un usuario final autenticado;
  * interfaz estándar: formulario completo;
* Utilizando un [formulario](https://help.glpi-project.org/glpi-12/administration/forms.md#public-access) accesible para cualquier persona que tenga el enlace al mismo.

### Interfaz de apertura de tickets anónimos para usuarios no autenticados

Se puede acceder a esta interfaz en la URL [http://front/helpdesk.html](http://front/helpdesk.md); permite a los usuarios que no tienen una cuenta en GLPI enviar un formulario de notificación de incidente a la mesa de ayuda. Una vez completado y enviado, un correo confirmará la apertura del ticket.

El formulario se puede personalizar modificando directamente el archivo `helpdesk.html`.

De forma predeterminada, el ticket se crea en la entidad raíz.

### Apertura de un ticket en la interfaz gráfica

Desde GLPI11, los [formularios ](https://help.glpi-project.org/glpi-12/administration/forms.md)son nativos. El [catálogo de servicios](https://help.glpi-project.org/glpi-12/assistance/service-catalog.md) le permite poner formularios a disposición de los usuarios para simplificar la creación de tickets.

Si se utilizan plantillas (consulte [Uso de plantillas](broken://pages/urokXpwsBqN6OGeviODc#ticket-templates)), algunos campos pueden hacerse obligatorios, predefinidos u ocultarse al abrir el ticket (contenido, título y/o categoría). Si falta un campo obligatorio, el ticket no se abrirá.

Los diferentes campos se describen en [Gestionar tickets](https://help.glpi-project.org/glpi-12/assistance/tickets/ticketmanagement.md).

Es posible adjuntar al ticket uno o más documentos en una sola operación.

Al activar la opción **Usar texto enriquecido para asistencia** en la configuración general, el campo *Descripción* del ticket se podrá formatear como HTML. Además, estará disponible una zona adicional para arrastrar y soltar imágenes, por ejemplo, capturas de pantalla. Se agregará automáticamente una etiqueta a la descripción para formalizar el contenido de la solicitud.

#### Formularios

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/3n0fwR7vJUGmfz3aO4UB/example_forms.png" alt="Example of service catalog"><figcaption><p>Ejemplo de catálogo de servicios</p></figcaption></figure>

Los formularios simplifican el proceso de creación de tickets para los usuarios. Mediante un catálogo de servicios, guían a los usuarios hacia el formulario correcto para que puedan responder a una serie de preguntas predefinidas, lo que les permite crear su solicitud de forma independiente.

Es posible filtrar la visibilidad de un formulario para usuarios, perfiles y grupos con el fin de restringir el acceso a sus formularios. También es posible hacerlos visibles para usuarios que no estén autenticados en GLPI.

<a href="https://help.glpi-project.org/glpi-12/administration/forms.md" class="button secondary">Configurar formularios</a>

#### Interfaz simplificada

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/XbUcHoa7mUO7nTzmwt3B/ticket_simplified_interface.png" alt=""><figcaption></figcaption></figure>

Esta interfaz permite a un usuario autenticado abrir rápidamente un ticket, para sí mismo o por [delegación](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md) para otra persona.

El formulario de apertura de ticket puede ir acompañado de un mensaje que invite al usuario a verificar su información personal (ubicación, número de teléfono) para que los técnicos puedan contactarle fácilmente.

Campos específicos:

* **Informarme sobre las acciones tomadas**: Aparece si el seguimiento por correo electrónico está configurado, consulte la [gestión de notificaciones](#configure_notifications). Si se establece en `Yes`, se mantendrá informado al solicitante por correo electrónico sobre los diferentes procesos del ticket. El campo *Correo electrónico* contiene la dirección de correo electrónico a la que se enviarán las notificaciones. Si se definen varias direcciones de correo electrónico, GLPI seleccionará el correo electrónico predeterminado definido en las preferencias del usuario. Es posible seleccionar otra dirección de correo electrónico o introducir una dirección si el perfil del usuario no menciona ningún correo electrónico;
* **Elementos asociados**: Permite asociar un elemento del inventario al ticket. El contenido de la lista depende de los parámetros definidos en el perfil del usuario (consulte [Administrar perfil de usuario](https://help.glpi-project.org/glpi-12/administration/profiles/profiles.md)).
* **Observadores**: Permite agregar un observador y definir los parámetros de notificación.

!!! tip
    Los usuarios pueden agregar nuevas direcciones de correo electrónico al perfil, consulte [Administrar preferencias](broken://pages/LOLrF1HdlNWsNH0Z0kPj).

!!! warning
    Si se agregan imágenes o documentos al ticket, es importante añadirlos **después** de haber llenado **todos** los campos obligatorios marcados con una estrella roja, debido a que la recarga del formulario de apertura del ticket provocada por un campo obligatorio faltante elimina las imágenes o documentos adjuntos.

Un mensaje confirma la creación del ticket, al cual se puede acceder haciendo clic en el número del ticket resaltado en verde.

#### Interfaz estándar

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/No5RPz613tw69MBDkk1U/ticket_standard_interface.png" alt=""><figcaption></figcaption></figure>

Para crear un ticket, vaya al menú **`Assistance` > `Ticket`** y luego haga clic en el botón de agregar con el ícono **`+ Add`**.

Al agregar una nueva imagen desde la pestaña *Documents* del ticket, la etiqueta generada también se puede usar para insertar la imagen en la descripción del ticket.

Un mensaje confirma la creación del ticket, al cual se puede acceder haciendo clic en el número de ticket.

También se puede realizar una solicitud de [validación](https://help.glpi-project.org/glpi-12/assistance/tabs/approvals.md) al abrir el ticket indicando el usuario validador deseado.

!!! info
    Al completar el solicitante asignado, el técnico o el grupo, se muestra información sobre la cantidad de tickets que esta persona o este grupo tiene abiertos o tiene a su cargo. De igual manera, al seleccionar un ítem, se muestra una vista simplificada de los tickets actuales para este ítem.

## Abrir un ticket por correo

La apertura de un ticket por correo se realiza enviando un correo a una dirección de correo electrónico definida en el recolector.

Al recibir el correo, se abrirá un ticket automáticamente:

* El asunto del mensaje se convertirá en el título del ticket;
* El cuerpo se convertirá en la descripción del ticket;
* Cc: se convertirá en observadores si los correos electrónicos son conocidos en GLPI;
* Los archivos adjuntos se convertirán en documentos adjuntos del ticket.

<a href="https://help.glpi-project.org/glpi-12/setup/collectors.md" class="button secondary">Configure my receiver</a>

## Abrir un ticket automáticamente

Este mecanismo se activa a través de tickets recurrentes.

<a href="https://help.glpi-project.org/glpi-12/assistance/recurrentticket.md" class="button secondary">Configure recurrent ticket</a>


---