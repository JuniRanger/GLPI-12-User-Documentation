[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones en Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/search-result-display.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Visualización de resultados de búsqueda

Esta pestaña muestra todas las páginas de búsqueda de GLPI y permite agregar/modificar/eliminar columnas desde la vista global de cada objeto de GLPI.

También puede realizar una acción masiva para restablecer las columnas de búsqueda de los elementos seleccionados a sus configuraciones predeterminadas.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/kvIaIlaV9SxrlGNiBXHy/view_search_result.png" alt=""><figcaption><p>Visualización de resultados de búsqueda general</p></figcaption></figure>

!!! info
    Para que la vista personalizada que modifica a través de esta opción sea visible para los usuarios, debe <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/P5sOt8H6qdqDrZ7mFCHG/personnal_view.png" alt="" data-size="original">no han sido creados** y debe estar en el mismo estado que se muestra en la imagen de abajo.

    **

***

## Modificar la vista del objeto

Puede modificar las columnas visibles haciendo clic en el objeto deseado.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/aIpkJ6z3DT8os3SSxl4p/modify_column.png" alt=""><figcaption></figcaption></figure></div>

* Añadir los elementos deseados de la lista desplegable y hacer clic. **+ Añadir**

o

* Haz clic en la "X" roja para eliminar una columna.

!!! tip
    Estas columnas también se pueden modificar desde la "<img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ktvHi7gDCQflFkN9cUcx/view_column.png" alt="" data-size="original">Seleccionar las columnas que se mostrarán por defecto**" opción en la parte superior derecha de cada objeto de GLPI.

    **

***

## Acción masiva

Puede restablecer la vista global de múltiples objetos de forma simultánea.

* Seleccione los objetos deseados (o haga clic **seleccionar todo** al lado de **Acciones** botón)
* Haz clic en Acciones
* Restablecer a la configuración predeterminada

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Wsevwzp1NeQuROphXYw7/reset_default.png" alt=""><figcaption></figcaption></figure>

!!! info
    Esta acción restaurará las columnas predeterminadas tal como estaban en una nueva instalación.

    Esto solo funciona para los tipos de objetos propios de GLPI, o para los complementos habilitados que admiten esta acción.


---