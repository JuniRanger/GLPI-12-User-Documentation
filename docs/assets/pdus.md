> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible en formato [Markdown](https://help.glpi-project.org/glpi-12/assets/pdus.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# PDUs

`PDU (Power distribution unit)` enumera todos los elementos utilizados para administrar y monitorear la distribución eléctrica en un rack o centro de datos.

![global view PDUs](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Dj7M3mB5nl7lbUwc1pXY/pdu.png)

En un formulario de PDU, está disponible la siguiente información:

!!! info
    Es posible utilizar [plantillas con PDUs](broken://pages/urokXpwsBqN6OGeviODc).

![Details view PDUs](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/AW1UJcI0v5Sxwut9OVNx/pdu-details.png)

* Nombre
* [Posición en el centro de datos](https://help.glpi-project.org/glpi-12/tabs/common_fields/data_center_position.md)
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Modelo](https://help.glpi-project.org/glpi-12/tabs/common_fields/model.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Tipo de dispositivo](https://help.glpi-project.org/glpi-12/tabs/common_fields/asset_type.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)

***

## Análisis de impacto

El [Análisis de impacto](https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md) permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Este se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir a Análisis de impacto</a>

***

## Conexiones

[Conexiones](https://help.glpi-project.org/glpi-12/assets/tabs/plugs.md) muestra el número de enchufes disponibles en la PDU.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/plugs.md" class="button secondary">Ir a Conexiones</a>

***

## Puertos de red

Esta pestaña permite administrar los puertos de red asociados a un equipo. La información que se puede ver es:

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

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña "Gestión" del formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de administrar tipos de contratos tales como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar los contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.
* Documentos

La pestaña [document](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Tickets

Ver todos los Ticket vinculados al elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Tickets</a>

***

## Problema

Esta pestaña hace referencia a todos los Problemas relacionados con el hardware. Los Problema también se pueden vincular a Ticket, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a problemas</a>

***

## Cambio

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puedes vincular un cambio directamente, puedes hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puedes crear un nuevo cambio desde esta página, el cual se vinculará al material que hayas seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier modificación realizada en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está completo, significa que la acción se realizó de forma automática (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (por ejemplo, con el campo de ubicación: Cambio de Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***


---