> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/tabs/rack_items.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Elementos

Los racks permiten una gestión precisa y visual de la infraestructura física de un parque informático. Facilitan la gestión del espacio, la planificación de adiciones de equipos y el monitoreo de intervenciones en un centro de datos.

![View items of rack](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Ldq9TxHOXd9tpp21eand/rack_items.png)

## Agregar un elemento

* Puede agregar un Activo haciendo clic en **+**

![Add item in rack](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/hPW3ULY7T0mXyZPoe8p5/rack_add_asset.png)

* Luego, elija su Activo en **tipo de elemento** y luego **Elemento**
* Seleccione las opciones asociadas:
  * Rack
  * Posición
  * Orientación (desde el punto de vista del rack)
  * Color de fondo
  * Posición horizontal (desde el punto de vista del rack)
  * Posición reservada

![select option for adding rack](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ALErRCiPOCmqz20fgc3Y/rack_add_asset_option.png)

* Después de hacer clic en **+ Añadir**, el material aparece en el rack en la posición indicada

!!! tip
    Si ha cometido un error, puede modificar toda la información haciendo clic en el lápiz del activo

!!! tip
    Puede arrastrar un elemento a otra ubicación para moverlo más rápido

## Eliminar un elemento

* Para eliminar un elemento, haga clic en el lápiz del elemento en cuestión
* Haga clic en **Eliminar permanentemente**

![Delete item](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/6rSaedBOoWdm4Ad7w6Z9/rack_delete_asset.png)

!!! info
    esto solo elimina la conexión con el rack, no el equipo en sí.

## Personalizar un elemento

Para que la información del cuadro de la derecha se complete (peso y potencia), debe ingresar estos valores manualmente.

![Space view](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/aVRgArrPRoMXQhYfmDUE/rack_space.png)

* En **Configuración > Desplegable > Modelos**, seleccione el tipo de activo que desea personalizar
* Seleccione el activo en cuestión
* Llene la información necesaria
* Puede agregar imágenes que serán visibles en el rack

![Custom an item](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/z8khhrX75gJsTJbwQI96/rack_custom_item.png)

Si no agregas una imagen, puedes establecer un color para cada elemento que agregues. También puedes alternar entre imágenes y colores usando el botón **images**

![View custom an item](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/luGm4MPU32BPkzNTmgrM/rack_view_custom_item.png)

## Unidades de potencia

Puedes agregar [PDUs](https://help.glpi-project.org/glpi-12/assets/pdus.md) desde las unidades de potencia.

* Haz clic en **+ Agregar**
* selecciona **en rack** o **ubicado en el lateral del rack**
* Elige la PDU en el elemento
* completa los siguientes campos
  * Rack
  * Posición
  * Orientación (vista desde el frente del rack)
  * Posición horizontal (vista desde el rack)
  * Color de fondo
  * Posición invertida

Si los datos de consumo se ingresan correctamente, se enviarán a las unidades de potencia

Para eliminar una PDU, haz clic en la imagen de la PDU:

![Delete PDU](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/vWHOTRtXVbNoYSYxnFPN/rack_delete_pdu.png)

Haz clic en **eliminar permanentemente**

![Delete PDU](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/3utArB4k07bT4ls8Rh7T/rack_delete_pdu1.png)


---