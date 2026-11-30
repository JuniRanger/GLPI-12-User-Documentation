> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/groups.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Grupos

![GLPIroups - Global view](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8HDk5Cdq24MBc0DHQETh/group_view.png)

La pestaña Grupos permite agregar, modificar, eliminar y buscar grupos.

Los grupos se pueden definir en una estructura jerárquica para facilitar la navegación y la búsqueda.

```
[🏢 Direction / Management]
   └── [🏬 IT Division]
          └── [🛠️ L3 Support]
                 └── [🌐 Network]
                        └── [🔌 LAN]
```


## Beneficios prácticos

1. **Herencia y visibilidad de tickets**: Un técnico del grupo "Red" verá los tickets asignados al grupo secundario "LAN", mientras que un técnico del grupo "LAN" no verá necesariamente los tickets de otras sucursales.
2. **Asignación automática**: Es posible apuntar a un equipo específico con gran precisión para la asignación de hardware (por ejemplo, asignar un switch al grupo Red > LAN) o para las reglas de gestión de tickets.
3. **Visualización de ruta de navegación**: En una lista desplegable o informe, el nombre completo "**`L3 Support`** > **`Network`** > **`LAN`**" deja claro de inmediato qué subequipo está involucrado, eliminando cualquier riesgo de confusión.

Los grupos se pueden utilizar de varias maneras para agrupar a los usuarios por:

* **Habilidades**: para la mesa de ayuda, por ejemplo, técnicos de red o administradores de bases de datos,
* **Grupos organizacionales**: por ejemplo, todas las computadoras de la gerencia o del departamento de contabilidad, pero también un conjunto de personas a notificar.

## Opciones disponibles

Hay opciones disponibles para ajustar estos comportamientos.

Visible en un ticket:

* **Requester**: permite que el grupo actúe como solicitante;
* **Observer**: permite que el grupo actúe como observador;
* **Assigned to**: permite que se le asigne un ticket al grupo;
* **Task**: permite que se le asigne una tarea al grupo;
* **Can be notified**: destinatario de las notificaciones;

Visible en un proyecto:

* **Can be manager**: permite la gestión del [project](https://help.glpi-project.org/glpi-12/tools/projects.md);

Puede contener:

* activos
* usuarios.

### Tipos de grupos

En un formulario de ítem, hay 2 nociones de grupos disponibles:

* [Grupo técnico](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md) que indica qué grupo de personas está a cargo del activo (el equivalente para un grupo del responsable técnico)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md) que indica a qué grupo de ítems pertenece.

!!! info
    El grupo técnico puede permitir la asignación automática de un ticket a un grupo de técnicos; consulte las categorías de tickets en el capítulo [configurar desplegables](https://help.glpi-project.org/glpi-12/setup/general/assistance.md). Asimismo, se puede utilizar en las [Reglas de negocio para tickets](broken://pages/dwib6SyJRK40nqz06qvy).

!!! tip
    Si todas las opciones se establecen en *No*, el grupo no aparecerá en ninguna lista de selección; esto puede ser útil para un grupo que se elimina y se conserva por motivos de historial, o para agregar grupos vacíos en la estructura jerárquica.

### Responsable

Un grupo puede tener uno o más responsables, concepto que luego se puede utilizar para las notificaciones, por ejemplo, para enviar un correo electrónico al o a los responsables del grupo cuando se abre un ticket; consulte la [gestión de notificaciones](#configure_notifications).

Los conceptos de responsable se pueden configurar en la pestaña "Usuarios".

### Delegado

De forma predeterminada en GLPI, un usuario abre un ticket para sí mismo. La delegación de grupos permite autorizar a un usuario a abrir un ticket en nombre de su grupo (o de un grupo del cual es responsable).

* Un ejemplo práctico: una asistente ejecutiva abre un ticket de TI para todo el departamento de *Contabilidad*. Gracias a la delegación, el ticket se vincula al grupo *Contabilidad* y todos los miembros del departamento pueden realizar un seguimiento de su progreso.

### Asignación

La asignación de un usuario o un grupo puede ser estática y realizarse mediante la interfaz de GLPI, o dinámica cuando se extrae automáticamente del directorio LDAP.

Un grupo está vinculado a la entidad en la que se crea y luego puede ser visible en las subentidades.

### Importación

Desde la lista de grupos, se puede importar un grupo desde un directorio LDAP mediante el botón *Enlace de directorio LDAP* si se utiliza autenticación externa y se otorga la autorización "Auth and sync update" en el perfil. La asignación de usuarios a los grupos será automática, consulte [Perfiles](https://help.glpi-project.org/glpi-12/administration/profiles/profiles.md). Si hay varios directorios configurados, se propone la elección entre directorios; de lo contrario, el formulario de búsqueda es directamente accesible.

Dependiendo de cómo busque los grupos (consulte [Autenticación de usuarios desde directorios LDAP](https://help.glpi-project.org/glpi-12/setup/authentication/ldap.md)), aparecen un **Filtro de búsqueda en los grupos** y/o un **Filtro de búsqueda de usuarios**. Estos permiten afinar la lista que se va a importar. Si existen múltiples Entidades en GLPI, es necesario seleccionar la Entidad de destino del grupo, así como su visibilidad en las subentidades.

!!! info
    La importación de grupos no se puede filtrar por entidad. Además, no hay ninguna función de sincronización de grupos disponible. La única forma de actualizar desde un directorio la lista de miembros de un grupo es volver a sincronizar a los usuarios, consulte [Importar usuarios desde una fuente externa](https://help.glpi-project.org/glpi-12/administration/users/usersimport.md).

***

## Importar grupos

En **`Administration`** > **`Groups`** > **`LDAP directory link`** (en la parte superior de la página), tiene la opción de importar grupos. Dependiendo de la configuración realizada, los usuarios se administrarán de forma dinámica.

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lhwZ1vCDZI9gDmQqLBQz/group_import.png" alt="Add groups from LDAP"></div>

<a href="https://help.glpi-project.org/glpi-12/setup/authentication/ldap.md" class="button secondary">Ir a Configuración LDAP</a>

***

## Subgrupos

Esta pestaña permite agregar un subgrupo al grupo seleccionado y enumera los subgrupos existentes. Cada subgrupo creado también será visible en **`Administration`** > **`Groups`**

***

## Elementos utilizados

La pestaña Elementos utilizados enumera los elementos para los cuales el campo *Grupo* corresponde al grupo actual. La búsqueda se puede ampliar a los subgrupos, así como a los miembros del grupo (campo *Usuario* del elemento).

***

## Elementos administrados

La pestaña Elementos administrados lista los elementos para los cuales el campo *Grupo técnico* corresponde al grupo actual. La búsqueda se puede ampliar a los subgrupos, así como a los miembros del grupo (campo *Gerente técnico* del elemento).

<a href="https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md" class="button secondary">Ir al Grupo a cargo</a>

***

## Vínculo con el directorio LDAP

Esta pestaña solo aparece si se otorga la autorización "Actualización de autenticación y sincronización" en el perfil; recopila la información que permite a GLPI encontrar el grupo y sus usuarios en el directorio LDAP.

***

## Seguridad

En esta pestaña puede forzar o no el uso de 2FA para un grupo específico

<a href="https://help.glpi-project.org/glpi-12/manage-my-preferences/manage-my-preferences.md#two-factor-authentication-2fa-tab" class="button secondary">Ir a 2FA</a>

***

## Usuarios

Esta pestaña permite agregar un usuario a este grupo definiendo si el usuario agregado es *gerente* del grupo. También lista los usuarios de este grupo con la posibilidad de buscar por este criterio y también en los subgrupos del grupo actual.

<a class="button secondary">Ir a Administrar el grupo de usuarios</a>

***

## Notificaciones

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/dfDGEewHe3BO9QVufD6G/notifGroup.png" alt="images/notifGroup.png"><figcaption><p>Lista de notificaciones para las cuales el destino es un grupo o el supervisor de un grupo</p></figcaption></figure>

***

## Tickets creados

Enumera todos los tickets creados por el grupo o asignados a este. Si un miembro del grupo crea un ticket pero el solicitante no es explícitamente el grupo en sí, el ticket no aparecerá aquí. Seleccionar "Mostrar todo" despliega todos los tickets creados o asignados y te redirige a **`Assistance`** > **`Tickets`**.

<a href="https://help.glpi-project.org/glpi-12/assistance/tickets.md" class="button secondary">Ir a Tickets</a>

***

## Tickets creados

Tickets hace referencia a todos los tickets creados por el grupo.

<a href="https://help.glpi-project.org/glpi-12/assistance/tickets.md" class="button secondary">Ir a Tickets</a>

***

## Problemas creados

Problemas hace referencia a todos los problemas creados y asignados al grupo.

<a href="https://help.glpi-project.org/glpi-12/assistance/problems.md" class="button secondary">Ir a Problemas</a>

***

## Notas

Nota te permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todos*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---