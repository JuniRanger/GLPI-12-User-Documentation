> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/passives_devices.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Dispositivos pasivos

Los dispositivos pasivos enumeran equipos que no procesan datos activamente, pero que aun así desempeñan un papel esencial en la infraestructura de TI. A menudo se utilizan para la conectividad o la transmisión de señales (como un panel de conexiones, un switch no gestionable, etc.).

!!! info
    Los dispositivos pasivos no se pueden agregar al inventario automático.

!!! info
    Es posible utilizar [plantillas con dispositivos pasivos](https://help.glpi-project.org/glpi-12/overview/template-management-in-glpi.md).

En un formulario de dispositivo pasivo, está disponible la siguiente información:

* Nombre
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Modelo](https://help.glpi-project.org/glpi-12/tabs/common_fields/model.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Tipo de dispositivo pasivo](https://help.glpi-project.org/glpi-12/tabs/common_fields/asset_type.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)

![Passive devices details view](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-725edb2234cb693f91d0eb2cd8aaa5bedf491878%2Fpassive-devices.png?alt=media)

***

## Puertos

Los puertos son la lista de puertos físicos presentes en el hardware. Estos puertos pueden ser Ethernet, USB, HDMI, etc. Esta información no puede ser devuelta por el inventario automático, por lo que debe agregarla manualmente.

Permite conectar el hardware mediante cables. El puerto también está vinculado al objeto [cables](https://help.glpi-project.org/glpi-12/assets/cables.md)

<a href="https://help.glpi-project.org/glpi-12/tabs/sockets.md" class="button secondary">Ir a Puertos</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña 'Gestión' en el formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de gestionar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* realizar un inventario de todos los contratos relacionados con los Activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.
* Documentos

La pestaña [document](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Ticket

Ver todos los ticket vinculados al elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Ticket</a>

***

## Problemas

Esta pestaña se refiere a todos los problemas relacionados con el hardware. Los Problemas también se pueden vincular a ticket, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a problemas</a>

***

## Cambio

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puedes vincular un cambio directamente, puedes hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puedes crear un nuevo cambio desde esta página, el cual se vinculará al material que hayas seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización de inventario automática).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para listas desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *All*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---