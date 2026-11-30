> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/data-centers/server-room.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Sala de servidores

Una sala de servidores se representa en GLPI mediante un mapa esquemático. Este mapa muestra el espacio disponible en la sala para ubicar racks.

Una sala de servidores puede estar asociada a un centro de datos y a una ubicación.

![A GLPI server room](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-0f3998355c49a959526d53124ae52a0323d27359%2Fserver-room-en.png?alt=media)

Puede especificar los detalles de su centro de datos:

* Nombre
* Posición en el centro de datos
* Centro de datos
* Ubicación
* Número de columnas
* Número de filas
* Ancho de celda
* Alto de celda
* Imagen de fondo (plano)

***

## Racks

Esta pestaña permite visualizar y modificar el mapa de una sala de servidores agregando directamente en el mapa los racks que componen la sala.

Si la sala contiene muchos elementos, es posible cambiar de una vista de cuadrícula a una vista de lista.

![Map of a server room](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-703b4a6719de787acabff590a715ddc54405104e%2Fserver-room-rack-en.png?alt=media)

!!! info
    El mapa es una cuadrícula definida por un número de líneas y columnas. Cada rack ocupa un cuadrado.

    La imagen de fondo puede mejorar la visualización de la sala, en particular si dicha imagen ha sido generada por una herramienta dedicada.

## Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Este se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir al Análisis de impacto</a>

***

## Gestión

Gestión de la información financiera y administrativa, esta información es visible en la pestaña 'Gestión' en el formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Contratos

GLPI admite la gestión de contratos, para administrar tipos de contrato como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar los contratos en la gestión financiera de GLPI
* anticipar y seguir la renovación de contratos.
* Documentos

La pestaña [documento](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.) Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.) Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Envía el archivo de objeto de GLPI a otra URL de tu elección, o genera un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Tickets

Ver todos los tickets vinculados al elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Tickets</a>

***

## Problema

Esta pestaña se refiere a todos los problemas relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a Problema</a>

***

## Cambio

Cambios lista todos los cambios relacionados con un material. Desde esta pestaña no puedes vincular un cambio directamente, puedes hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puedes crear un nuevo cambio desde esta página, el cual se vinculará al material que hayas seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó de forma automática (Por ejemplo: actualización automática de inventario).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---