> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/profiles/assistancetab.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Pestaña Asistencia

## Permisos de asistencia

### Interfaz simplificada

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/sWk5Af5L14WYZcJeUlqS/authorizations_assistance_self_service.png" alt="../images/assistancePO.png"><figcaption></figcaption></figure>

**Plantillas de ticket predeterminadas**: plantillas predeterminadas para Tickets, Cambios y Problemas que se aplicarán al perfil.

!!! info
    Dado que la plantilla se aplica al perfil, el cual es un elemento de la configuración general, la lista contiene únicamente las plantillas recursivas de la entidad raíz.

#### Permisos de tickets

* **Ver mi ticket**: ver todos los tickets de los cuales soy el autor, el solicitante o el observador, así como sus seguimientos públicos;
* **Create**: añade un menú **Create Ticket**. Si no tienes este permiso, al iniciar sesión serás dirigido a la lista de tickets. De lo contrario, serás redirigido a la página de inicio que muestra mis tickets, ordenados por estado, con el menú **Create ticket** como título de la tabla;
* **See Group Ticket**: ver los tickets creados que tienen a uno de mis grupos como solicitante u observador. Por ejemplo, si soy miembro del grupo *Management*, veré todos los tickets que tengan un solicitante en el grupo *Management*.

#### Permisos de seguimiento

* **See Public Ones**: ver todos los seguimientos tipificados como seguimientos públicos;
* **Update followups (author)**: modificar los seguimientos que has creado;
* **Add followup (requester)**: agregar un seguimiento a un ticket para el cual soy redactor o solicitante. Este derecho también te permite agregar un documento a un ticket;
* **Agregar seguimiento (grupos asociados)**: agregar un seguimiento a un ticket para el cual el grupo solicitante es uno de los grupos de los cuales soy miembro;
* **Agregar observador/técnico**: permitir al usuario agregar un observador o asignarlo directamente a un técnico.

#### Permisos de tareas

* **Ver las públicas**: ver todas las tareas tipificadas como tarea pública. Este permiso también permite mostrar la pestaña *Tareas* de un ticket.

#### Aprobaciones de tickets

* **Crear para requerimiento**: enviar una solicitud de validación para un ticket de tipo requerimiento;
* **Crear para incidente**: enviar una solicitud de validación para un ticket de tipo incidente;
* **Aprobar un requerimiento**: responder a una solicitud de validación referente a un ticket de tipo Requerimiento. Tener este permiso hace que aparezca en la lista de personas que pueden validar.
* **Aprobar un incidente**: responder a una solicitud de validación relacionada con un Ticket de tipo Incidente. Tener este derecho hace que aparezcas en la lista de personas que pueden validar.

La pestaña *Validación* solo aparecerá en el ticket si tienes uno de los permisos de creación de validaciones. De lo contrario, solo se mostrará si tienes uno de los permisos de validación y únicamente si el tipo del ticket corresponde al permiso.

#### Configuración de menciones

Esta opción permite a los usuarios mencionar a personas en sus tickets/seguimientos.

!!! warning
    Tenga en cuenta que este derecho también está restringido a nivel de Entidad. Una persona de la Entidad A no puede mencionar a otro usuario de la Entidad B si las dos Entidades no permiten la recursividad.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/9TBus6cGkB3TzSQRspwW/authorization_mention.png" alt=""><figcaption></figcaption></figure>

#### Permisos de asociaciones

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/w3TfgUgAMuJsIETULfx1/authorization_association.png" alt="../images/associations.png"><figcaption><p>Permisos de asociaciones</p></figcaption></figure>

* **Ver el hardware de mis grupos**: activo cuyo tipo está autorizado y del cual soy miembro del grupo;
* **Enlace con elementos para la creación de tickets**:
  * **Mis dispositivos**: activos cuyo tipo está autorizado y de los cuales soy el usuario;
  * **Todos los elementos**: todos los activos de mi entidad cuyo tipo está autorizado.
* **Elementos asociables a un ticket**: tipos de activo con los que se puede asociar un ticket. Para agregar un tipo, simplemente haga clic en el área blanca y elija el tipo autorizado o *Todos* si desea autorizar todos los tipos. Para eliminar un tipo, simplemente haga clic en la cruz a la izquierda de su nombre o en *Ninguno* si no desea permitir ningún elemento asociado

<details>

<summary>Elementos autorizados</summary>

* Computadoras
* Monitores
* Dispositivos de red
* Periféricos
* Teléfonos
* Impresoras
* Software
* Licencias
* Certificados
* Líneas
* Salas de servidores
* Racks
* Gabinetes
* Clústeres
* PDUs
* Dominios
* Registros de dominios
* Dispositivos (Appliances)
* Tarjeta SIM
* Dispositivos pasivos
* Instancias de base de datos
* Bases de datos
* Cables

!!! info
    Si crea elementos utilizando definiciones de Activos, también aparecerán en la lista.

</details>

### Interfaz estándar

No se detallarán los campos comunes con la interfaz simplificada. No se enumerarán los 7 permisos estándar (consulte [Descripción de permisos](https://help.glpi-project.org/glpi-12/administration/profiles/profiles.md)).

#### Plantilla y objetos ITIL

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/enn7j4tUXEPsaR8DeeA9/authroization_ticket_standard_interface.png" alt="../images/assistance_general.png"><figcaption><p>Plantillas ITIL predeterminadas</p></figcaption></figure>

* **Plantillas ITIL predeterminadas**: plantillas predeterminadas para Ticket, Cambio y Problema que se aplicarán al perfil;

!!! info
    La plantilla que se aplica al perfil, que es un elemento de la configuración general; la lista contiene solo las plantillas recursivas de la Entidad raíz.

* **Plantillas**: gestionar plantillas de ticket/cambio/problema;
* **Motivos de pendiente**: gestionar motivos de pendiente.

#### Permisos de Tickets

Esta sección también incluye **costos** relacionados con los tickets y **tickets recurrentes**.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/rMJjvY8rKEDSv9jEizMV/authroization_ticket_standard_interface.png" alt="../images/tickets.png"><figcaption><p>Permisos de Ticket</p></figcaption></figure>

* **Ver mis tickets:** ticket que he solicitado o que me ha sido asignado;
* **Ver todos los tickets**: ver todos los tickets creados en la Entidad;
* **Ver tickets de grupo**: ver todos los tickets asignados a mi(s) grupo(s);
* **Ver asignados**: ver los tickets para los cuales soy el técnico o tengo uno de mis grupos como grupo de técnicos;
* **Asignar**: agregar un técnico, un grupo de técnicos o un proveedor a un ticket;
* **Robar**: convertirse en el técnico asignado al ticket. En este caso, la lista de técnicos que se pueden asignar al ticket solo incluirá el nombre de la persona conectada;
* **Estar a cargo**: ser asignado a un ticket. Todos los usuarios de este perfil que tengan esta opción habilitada estarán presentes en la lista de técnicos que se pueden asignar a un ticket. Esta opción también permite a los usuarios con este perfil actualizar ciertos campos en los tickets asignados a ellos, incluso si no tienen permisos de actualización;
* **Cambiar la prioridad**: cambiar la prioridad para hacer que un incidente tenga prioridad Mayor, entre otras cosas. Por lo tanto, modificar la prioridad cancela el cálculo automático definido en la configuración general.
* **Aprobar solución / responder encuesta (mi ticket)**: le permite aprobar una solución o aceptar o rechazar una encuesta de satisfacción
* **Ver nuevos tickets**:

A partir de GLPI 11, ahora es posible definir si un perfil puede ver o no los tickets con el estado Nuevo.<br>

En la página de tickets, los usuarios verán todos los tickets que les conciernen, es decir:

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WuPpmMUUvSaZCFbCvqKm/authorization_view_new.png" alt=""><figcaption><p>Perfil con el derecho de ver nuevos tickets</p></figcaption></figure>

* Tickets asignados directamente a ellos;
* O aquellos asignados a sus grupos;
* Así como los ticket con el estado nuevo.

Una vez que se deshabilita esta opción, todos los usuarios con este perfil solo verán los ticket que les conciernen. Por lo tanto, los ticket con el estado "nuevo" dejarán de ser visibles.

**Casos especiales :**<br>

1. **Mi usuario está involucrado en un nuevo ticket**

Si mi usuario está involucrado en un ticket entrante (como *Solicitante*, *Observador* o *Técnico*), este permanecerá visible para ellos, incluso si la opción **Ver nuevos tickets** está deshabilitada.<br>

2. **El perfil de mi usuario tiene el derecho de "Ver todos los tickets"**

El **View all tickets** option takes precedence over the **View new tickets** option. This means that if **View all tickets** is enabled, the user will continue to see *New* tickets, even if the **View new tickets** option is disabled.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lkkRMH6IkWccBVb7TYix/authorization_all_no_new.png" alt=""><figcaption><p>Profile with the right to ‘View all tickets’ and without the right to ‘View new tickets’</p></figcaption></figure>

All tickets are therefore visible to the user. The fact that the ‘View new tickets’ right is disabled is not taken into account.

#### Problems permissions

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/LQwkt15KCv0wu21jcyAH/authorizations_problems.png" alt="../images/problems.png"><figcaption><p>Permisos de problemas</p></figcaption></figure>

* **Ver (autor)**: ver los problemas para los cuales soy un solicitante, o un miembro del grupo solicitante, o un observador, o un miembro del grupo observador, o el técnico asignado, o miembro del grupo asignado.
* **Ver todo**: ver todos los datos de un problema.

#### Permisos de cambios

Esta parte también incluye **validaciones** y **cambios recurrentes**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/MsdDCr5DAP5uVG6vkahS/authorizations_changes.png" alt="../images/changes.png"><figcaption><p>Permisos de Cambio</p></figcaption></figure>

* **Ver (autor)**: ver los cambios de los cuales soy el solicitante, o miembro del grupo solicitante, u observador, o miembro del grupo de observadores, o el técnico asignado, o miembro del grupo asignado.
* **Responder a encuesta (mi cambio)**: permitirme responder a una encuesta de satisfacción sobre los cambios que he solicitado.

#### Permisos de seguimientos

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/TT24j4A8N65pfP87WPtv/authorizations_followup.png" alt="../images/followups_and_tasks.png"><figcaption><p>Permisos de seguimientos</p></figcaption></figure>

* **Ver privados**: ver todos los seguimientos tipificados como seguimiento privado.
* **Actualizar todos**: modificar todos los seguimientos, sin importar el autor.

!!! info
    Un técnico asignado a un ticket o miembro del grupo asignado también puede modificar todos los seguimientos.

* **Agregar a todos los elementos**: agregar un seguimiento a todos los elementos de la entidad;
* **Ver privados**: ver todos los seguimientos/tareas marcados como privados;
* **Actualizar todos**: modificar todas las tareas, sin importar el autor;
* **Agregar (grupos asociados)**: Agregar grupos a la tarea del ticket.

!!! info
    Un técnico asignado a un ticket o miembro del grupo asignado también puede modificar todas las tareas.

* **Agregar a todos los tickets**: agregar una tarea a todos los tickets de la entidad.

#### **Menciones**

Consulte [mentions ](#mentions-configuration) para obtener más detalles.

#### Permisos de aprobaciones:

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/mwcw2xteevE6guZXKY4u/authorizations_approvals.png" alt=""><figcaption></figcaption></figure>

* **Crear**: enviar una solicitud de aprobación
* **Depurar**: eliminar una solicitud de aprobación
* **Validar**: responder a una solicitud de aprobación. Tener este derecho hace que aparezca en la lista de personas que pueden validar.

La pestaña *Aprobaciones* solo se mostrará en el ticket si tiene uno de los permisos de *Validación*.

#### Permisos de asociación

Consulte [Association ](#associations-permissions) para obtener más detalles

#### Visibilidad y permisos de planificación

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/zrx8RT7GoylxnpfN4CCP/authorizations_permissions.png" alt="../images/planning_visibility.png"><figcaption><p>Permisos de visibilidad de planificación</p></figcaption></figure>

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/bG5hDEArJnMHRJ53LTCq/authorization_planing.png" alt="../images/planning.png"><figcaption><p>Permisos de planificación</p></figcaption></figure>

* **Ver planificación personal**: solo ver mis datos de planificación.
* **Ver todas las planificaciones**: ver los datos de todas las planificaciones
* **Ver el horario de las personas en mis grupos**: ver los datos de las planificaciones de los miembros de mis grupos.

Dependiendo de los permisos del perfil, puede ver las notas publicadas en la planificación, así como las tareas de un ticket, un problema o un cambio.


---