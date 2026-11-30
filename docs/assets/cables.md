> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/cables.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Cables

Se puede gestionar cualquier tipo de cable (ethernet, USB, HDMI, etc.). Puede vincular un cable entre 2 dispositivos e indicar la ubicación física donde el cable está conectado a un dispositivo. También puede crear tickets, problemas, etc. a partir de este cable para una gestión completa.

![general view of cable](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-4c61a6007cabf5155400a12ed574cfc7dcd79098%2Fcables.png?alt=media)

## Agregar un cable

* Para agregar un cable, en **+ Agregar** en la parte superior de la pantalla,
* Agregue un/una:
  * Nombre
  * [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
  * [Tipo de cable](#cable-type)
  * [Técnico a cargo](https://github.com/glpi-network/gitbook/blob/develop/manual/tabs/common_fields/technician-in-charge.md)
  * [Número de inventario](https://github.com/glpi-network/gitbook/blob/develop/manual/tabs/common_fields/inventory-number.md)
  * [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
    * [Cable strand](#cable-strand)
  * [Color](https://help.glpi-project.org/glpi-12/tabs/common_fields/color.md)

### Cable Type

Puede agregar el tipo de cable que vincula el hardware (USB, ethernet, HDMI, etc.). \* Seleccione el **tipo de cable** requerido \* Puede crear uno nuevo haciendo clic en **+**

![add new type of cable](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/7wIysiFUHMqSYrD8TBry/cable-add.png)

!!! info
    Puede ver la lista de tipos de cable en **configuración** > **desplegables** > **gestión de cables**

    <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lEKqWqtN5WS9TCt7Kpng/cable-view-type.png" alt="manage cable type" data-size="original">

### Cable Strand

### Enpoint

Puede vincular 2 dispositivos para descubrir qué cable los conecta y en qué [socket](https://help.glpi-project.org/glpi-12/tabs/sockets.md). Para estar vinculado a un socket, debe especificarse en el hardware correspondiente

* Para vincular dos materiales mediante un cable, seleccione el primer objeto en el extremo A

> - Tipo de activo
> - El activo
> - El modelo de conector
> - El conector
> - Si se ingresa para el equipo en cuestión, se agregará la posición.
> - Haga lo mismo con el extremo B

## Gestión

Si los ha activado, puede gestionar la [información financiera y administrativa](https://help.glpi-project.org/glpi-12/tabs/management.md)

## Tickets

Vea todos los tickets vinculados al elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a los tickets</a>

***

## Problemas

Esta pestaña se refiere a todos los problemas relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a los problemas</a>

***

## Cambios

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puedes vincular un cambio directamente, puedes hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puedes crear un nuevo cambio desde esta página, el cual se vinculará al material que hayas seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---