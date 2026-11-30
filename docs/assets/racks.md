> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/racks.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Racks

Un rack es una pieza de equipo, como un panel de conexiones o un gabinete de computadora, que se utiliza para organizar, alojar y conectar físicamente diferentes equipos de red y servidores en un centro de datos o sala técnica.

Un rack es un objeto dedicado en GLPI que representa virtualmente la estructura física de un rack o gabinete. Está diseñado para:

* **Organizar el equipo**: Un rack se utiliza para visualizar y gestionar el equipo físico (servidores, conmutadores, enrutadores, SAI, etc.)
* instalado en él.
* **Facilitar la gestión física**: Permite rastrear dónde está instalado el equipo en un espacio físico (sala técnica, centro de datos, etc.).
* **Optimizar el espacio**: Los racks ayudan a garantizar que el espacio se utilice de manera eficiente y que aún haya lugar para nuevos equipos.

![module assets - global view racks](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-b000afc949e13de08cb4ccb8025f49cf6c22c2f2%2Fracks.png?alt=media)

Cuando agrega un rack (mediante **+ Agregar** en la parte superior de la pantalla), puede agregar cierta información:

* Nombre
* [Posición en el centro de datos](https://help.glpi-project.org/glpi-12/tabs/common_fields/data_center_position.md)
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Grupo a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* Posición en la sala
* Número de unidades
* Altura
* Potencia máx. (en vatios)
* Peso máx.
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Tipo de rack](https://help.glpi-project.org/glpi-12/tabs/common_fields/asset_type.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Modelo](https://help.glpi-project.org/glpi-12/tabs/common_fields/model.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md)
* [Sala de servidores](https://github.com/glpi-network/gitbook/blob/develop/modules/management/data-centers.md#server-room)
* Orientación de la puerta en la sala (Norte, Este, Sur, Oeste)
* Ancho
* Profundidad
* Energía medida (en vatios)
* Color de fondo

***

## Elementos

La pestaña Elemento muestra la posición de cada elemento en el rack. Puede modificar, agregar o eliminar un elemento de su parque en su rack.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/rack_items.md" class="button secondary">Ir a Elemento</a>

***

## Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura, que muestra las dependencias e impactos en caso de pérdida de equipos. Este se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir a Análisis de impacto</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de administrar tipos de contrato como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y seguir la renovación de contratos.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contratos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un elemento (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Ticket

Ver todos los ticket vinculados al elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Ticket</a>

***

## Problema

Esta pestaña se refiere a todos los problemas relacionados con el hardware. Los problemas también se pueden vincular a ticket, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a problemas</a>

***

## Cambio

Cambio enumera todos los cambios relacionados con un material. Desde esta pestaña, no puedes vincular un cambio directamente, puedes hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puedes crear un nuevo cambio desde esta página, el cual se vinculará al material que hayas seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambio</a>

***

## Reservas

La pestaña de reservas te permite reservar equipo, ver el programa de reservas o cancelar la posibilidad de reservar este equipo. De forma predeterminada, el equipo no se puede reservar; primero debes autorizar esta acción manualmente.

<a href="https://help.glpi-project.org/glpi-12/tools/reservations.md" class="button secondary">Ir a Reservas</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier modificación realizada en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está completo, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa la diferencia entre el valor anterior y el nuevo (por ejemplo, con el campo de ubicación: Cambio de Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***


---