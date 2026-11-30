> Para consultar el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/search/saved-searches.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Búsquedas guardadas

GLPI ofrece un sistema para guardar búsquedas (marcadores). Estas búsquedas se administran a través de **`Tools`** > **`Saved searches`**.

***

## Guardar una búsqueda

Una vez realizada la búsqueda, se puede guardar usando el botón <i class="fa-bookmark-plus">:bookmark-plus:</i> disponible en el formulario de búsqueda.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-35ed29cb7641481cb0740b1c74adfbbb7e59d691%2Fsaved-your-search.png?alt=media" alt=""><figcaption><p>Guardar su búsqueda</p></figcaption></figure>

Luego, complete el formulario para finalizar su respaldo.

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/oD3aExDxn13APYKxoXto/save_search.png" alt="Saving a search"></div>

Hay dos tipos de búsquedas guardadas:

* **Búsquedas privadas**: Cada usuario puede crear sus propias búsquedas, las cuales serán accesibles únicamente para su creador.
* **Búsquedas públicas**: Solo pueden ser creadas por usuarios autorizados y son accesibles por todos los usuarios siempre que pertenezcan a las Entidades configuradas.

Se puede acceder a las búsquedas guardadas haciendo clic en el botón con forma de estrella en el menú de usuario.

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/a9Gsknyr93AgvdJDCqT9/saved_searches.png" alt="List of saved searches" width="305"></div>

Desde esta interfaz, es posible:

* Reordenar las búsquedas privadas (arrastrar y soltar); las búsquedas públicas usan ordenamiento automático.
* Seleccionar una búsqueda predeterminada (solo es posible una por tipo de objeto) haciendo clic en <i class="fa-star">:star:</i>
* Acceder a los resultados de búsqueda (simplemente haciendo clic en ella).
* Acceder a la interfaz de gestión de búsquedas guardadas, haciendo clic en <i class="fa-gear-complex">:gear-complex:</i> en la parte superior derecha.
* Fijar el panel haciendo clic en <i class="fa-thumbtack">:thumbtack:</i>

!!! warning
    Establecer una búsqueda particularmente pesada como la visualización predeterminada puede tener efectos catastróficos en el rendimiento general de la aplicación.

***

## Visualización de contadores

La configuración de GLPI se utiliza para definir si los contadores deben mostrarse o no. En el caso de la búsqueda, es un poco más complicado.

Esto se debe a que algunas búsquedas pueden tardar mucho tiempo (y recursos) en completarse. Para limitar el impacto en el rendimiento, las solicitudes más pesadas no se cuentan de forma predeterminada. Para que se pueda calcular el tiempo de ejecución de una consulta guardada, debe ejecutarse al menos una vez. También se ofrece una tarea programada para calcular los tiempos de ejecución regularmente (y así evitar solicitudes que se habrían vuelto pesadas con el tiempo).

Los administradores pueden anular el método de recuento automático y hacer que una búsqueda siempre se cuente o nunca se cuente. Esta posibilidad debe usarse con moderación.

***

## Configuración de alertas

Es posible configurar el envío de "alertas" en una búsqueda guardada utilizando el sistema de notificaciones de GLPI. El envío de una notificación se basa en el número de resultados devueltos por la búsqueda, en comparación con el operador elegido y el valor ingresado.

![Configuration of alerts on saved searches](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/kTY4FeDZzBIu70lxfa3e/saved_search_alert.png)

Las notificaciones utilizadas se muestran a modo de referencia desde la pestaña de configuración de alertas. Para la investigación privada, solo el usuario que creó la búsqueda puede recibir notificaciones, utilizando una plantilla proporcionada de forma predeterminada; en este caso, se vinculará una sola notificación.

Para las búsquedas públicas, se debe crear un evento específico, así como una notificación que lo utilice. Esto solo es posible desde la pestaña de configuración de alertas.

Una vez creada la notificación específica, debe configurarse asociándola a una plantilla y seleccionando los destinatarios deseados. Tenga en cuenta que es posible asociar varias notificaciones a la misma búsqueda a través del evento que le corresponde.

!!! info
    Mientras no se cree la notificación específica para una búsqueda pública, no será posible agregar alertas.

    <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/gp866DkSpSyePQfVd5dq/saved_searches_nonotif.png" alt="No saved search notification message" data-size="original">

***

## Mostrar búsquedas guardadas

Para ver sus búsquedas guardadas, haga clic en el icono <i class="fa-bookmark">:bookmark:</i> desde el menú deseado (activos, ticket, etc.)

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FDINaoRSDmijbolUnamLc%2Fdisplay-saved-earch.png?alt=media&amp;token=28fea6b8-f4f6-4a8b-a0aa-0b1e0f1cb2d3" alt=""><figcaption><p>Mostrar búsquedas guardadas</p></figcaption></figure></div>


---