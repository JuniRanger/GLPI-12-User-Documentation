> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles añadiendo `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/unmanaged_assets.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Activos no administrados

El equipo no administrado es aquel que no es administrado directamente por un agente de GLPI o un protocolo como SNMP, WMI, etc. A diferencia del equipo administrado, no reporta información automáticamente y debe actualizarse manualmente en el inventario. Estos dispositivos se han detectado durante un descubrimiento de red y se pueden convertir en otro tipo de objeto, ya sea manualmente o mediante la respuesta de SNMP.

![module assets - unmanaged assets](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/BOX4fxtqR3Nz23y4fBS2/unmanaged_assets_global_view.png)

!!! tip
    Tenga en cuenta que si modifica un campo manualmente, se considerará bloqueado. Esto evitará que sea modificado la próxima vez que se cargue el inventario automático.

    Para obtener más información, consulte [bloqueo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/broken-reference/README.md)

En un formulario de activo no administrado, está disponible la siguiente información:

![module assets - unmanaged assets details](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-5fe37e17cba7e273de26995c9d49fcda9f10e265%2Funmanaged-assets-view.png?alt=media)

* Nombre
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Credenciales SNMP](https://help.glpi-project.org/glpi-12/tabs/common_fields/snmp_credentials.md)
* [Red](https://help.glpi-project.org/glpi-12/tabs/common_fields/network.md)
* [Actualizar origen](https://help.glpi-project.org/glpi-12/tabs/common_fields/update_source.md)
* Dispositivo aprobado: Sí / No
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Número de nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_username.md)
* [Nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_user.md)
* [Sysdescr](https://help.glpi-project.org/glpi-12/tabs/common_fields/sysdescr.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* IP
* Concentrador de red: Sí/No

***

## Puertos de red

Esta pestaña permite administrar los puertos de red conectados a un equipo. La información que se puede ver es:

* Nombre
* Número de puerto
* MTU
* Velocidad
* Estado interno
* Último cambio
* Número de bytes de E/S
* Número de errores de E/S
* Dúplex
* VLAN
* Conectado a
* Conexión
* Eliminado

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/network-ports.md" class="button secondary">Ir a Puertos de red</a>

***

## Dominios

Puede adjuntar Dominios a su computadora. Los dominios también están vinculados a otros objetos como registros, Problemas, etc.

<a href="https://help.glpi-project.org/glpi-12/management/domains.md" class="button secondary">Ir a Dominios</a>

***

## Bloqueos

Los bloqueos se utilizan para evitar que un campo sea modificado cuando se carga el inventario. Puede bloquear/desbloquear los campos que desee en un objeto de GLPI.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/locks.md" class="button secondary">Ir a Bloqueos</a>

***

## Información de importación

La información de importación es aquella que se carga y se rige por las reglas de importación de equipos (**`Administration`** > **`Rules`** > **`Rules for import and link equipments`**)

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del Cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor anterior y el nuevo (Por ejemplo, con el campo de ubicación: Cambio de Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un ítem, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***

## Particularidad

### Acciones masivas

Este ítem tiene una acción masiva específica que permite convertirlo en otro tipo de objeto (computadora, impresora, etc.).

Puede convertirlo manualmente a través de esta acción masiva, o reportarlo mediante SNMP, WMI, etc.

![module assets - Convert unmanged asset](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lKxWRRfShDJ1W6q6N7L4/unmanaged_assets_massive_action.png)


---