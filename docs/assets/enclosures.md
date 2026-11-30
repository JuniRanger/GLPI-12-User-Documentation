> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/enclosures.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Gabinetes

Un gabinete es un tipo de equipo utilizado para administrar infraestructuras modulares, como servidores blade, bahías de almacenamiento o ciertos equipos de red.

Permite agrupar varios elementos físicos en una misma caja, manteniendo al mismo tiempo la gestión individual de los componentes.

!!! info
    Es posible utilizar [plantillas con gabinetes](https://help.glpi-project.org/glpi-12/tabs/templates.md).

![Global view enclosure](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-15b9dde999f017d4441fee52b3d605ee0e0cbb9b%2Fenclosure.png?alt=media)

Cuando agrega un gabinete (mediante **+ Agregar** en la parte superior de la pantalla), puede agregar cierta información:

* Nombre
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* Fuentes de alimentación (número de fuentes de alimentación)
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Modelo](https://help.glpi-project.org/glpi-12/tabs/common_fields/model.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)

***

## Análisis de impacto

El [Análisis de impacto](https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md) permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Esto se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir a Análisis de impacto</a>

***

## Elementos

La pestaña Elemento muestra la posición de cada elemento en el rack. Puede modificar, agregar o eliminar un elemento de su parque a su rack.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/rack_items.md" class="button secondary">Ir a Elemento</a>

***

## Componentes

Esta pestaña enumera los componentes de la PC:

* BIOS
* Procesador
* Memoria
* Disco duro
* Tarjeta de red
* Unidad
* Batería
* Tarjeta gráfica
* Tarjeta de sonido
* Controlador

Cada elemento tiene su [propia información](broken://pages/f806eccada9e25843aa6235c8f5a31c7c119e7f8) (nombre, modelo, marca, capacidad de memoria, número de núcleos/hilos, etc.).

<a href="broken://pages/f806eccada9e25843aa6235c8f5a31c7c119e7f8" class="button secondary">Ir a Componentes</a>

***

## Puertos de red

Esta pestaña permite administrar los puertos de red conectados a un equipo. La información que se puede visualizar es:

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

Gestión de información financiera y administrativa, esta información es visible en la pestaña "Gestión" en el formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Contratos

GLPI admite la gestión de contratos, para poder gestionar tipos de contrato como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y seguir la renovación de contratos.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contratos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Tickets

Vea todos los tickets vinculados al elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Tickets</a>

***

## Problemas

Esta pestaña se refiere a todos los problemas relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a problemas</a>

***

## Cambios

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña no puede vincular un cambio directamente, puede hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puede crear un nuevo cambio desde esta página, el cual se vinculará al material que haya seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Historial

La pestaña *Historial* se usa para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización de inventario automática).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***


---