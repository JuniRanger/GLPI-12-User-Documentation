> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/search/search.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Buscar información en GLPI

GLPI cuenta con un motor de búsqueda que permite mostrar un conjunto de elementos que cumplen con un cierto número de criterios. Las listas propuestas están paginadas. Una barra de navegación en la parte superior e inferior de la lista se utiliza para definir el número de elementos que se mostrarán por página y para navegar entre las páginas.

También está disponible un motor de búsqueda global (es decir, uno que puede utilizar datos de objetos de diferentes tipos).

Además de la lista de elementos correspondientes a los criterios establecidos, estas listas ofrecen algunas características adicionales:

* Exportación en diferentes formatos (CSV, PDF, ...)
* Acciones masivas (Bulk)
* Un sistema de [marcadores](https://help.glpi-project.org/glpi-12/search/saved-searches.md) para guardar búsquedas

***

## Realizar una búsqueda básica

La búsqueda básica permite realizar múltiples búsquedas configuradas y ordenadas en uno de los tipos del inventario. Dependiendo de los datos sobre los cuales se realice la búsqueda, se pueden proponer los siguientes operadores:

* `contains`
* `Not contains`
* `is`
* `is not`
* `greater than or equal to`
* `less than or equal to`
* `before`
* `after`

Buscar por fechas le permite especificar una fecha específica (*Specify a date*) o definirla en relación con la fecha actual (*Now*, *+* o *-* *X* *hour(s)*, *day(s)*, *month* o *year(s)*). También es posible especificar una búsqueda antes o después de una fecha dada, como intervalos definidos (*Monday*, *Last Saturday*, *Start of month*, *Start of year*, *Start of year*, etc.).

Para las etiquetas, es posible buscar un valor determinado (***`is`***). Si los menús desplegables pueden ser visibles en las subentidades, aparecen las opciones **`under`** y **`not under`**. Los criterios se agregan con el `+` sobre un fondo gris.

Por ejemplo, para encontrar computadoras con más de 1024 MiB de memoria y más del 80% de espacio libre en disco:

| -     | Tipo     | Campo                       | Comparación | Valor    |
| ----- | -------- | --------------------------- | ---------- | -------- |
| *-*   | *simple* | *Memoria*                    | *contiene* | `> 1024` |
| *Y * | *simple* | *Volúmenes - Porcentaje libre* | *contiene* | `> 80`   |

!!! info
    Una vez definidos los criterios, la búsqueda se inicia presionando el botón Buscar.

***

## Realizar una búsqueda multicriterio

La búsqueda multicriterio permite refinar la búsqueda extendiéndola a otros tipos de objetos mediante la adición de criterios de búsqueda globales. Este tipo de búsqueda se obtiene añadiendo criterios con el `+` sobre un fondo blanco.

Por ejemplo, para encontrar computadoras con más de 1024 MiB de memoria y más del 80% de espacio libre en disco, conectadas a un monitor de 17 pulgadas y que tengan instalado el software LibreOffice:

| -     | Tipo     | Campo                       | Comparación | Valor         |
| ----- | -------- | --------------------------- | ---------- | ------------- |
| *-*   | *simple* | *Memoria (Mio)*              | *contiene* | `> 1024`      |
| *Y* | *simple* | *Volúmenes > Porcentaje libre* | *contiene* | `> 80`        |
| *Y* | *múltiple*  | *Monitor > Tamaño*            | *contiene* | `17`          |
| *Y* | *multi*  | *Software > Name*           | *contiene* | `LibreOffice` |

***

## Elementos en la papelera

Algunos elementos en GLPI se pueden enviar a la papelera. Para verlos con el fin de restaurarlos o eliminarlos permanentemente, haga clic en el icono que representa una papelera de reciclaje. Para volver a la visualización de los elementos activos, vuelva a hacer clic en este icono.

***

## Realizar una búsqueda avanzada

<table><thead><tr><th width="203">Buscar</th><th>Descripción</th></tr></thead><tbody><tr><td><code>NULO</code></td><td><ul><li>Encontrar los registros con dicho campo vacío junto con un campo de fecha: &#x3C;número_de_meses o> número_de_meses</li><li>Buscar materiales con una fecha límite correspondiente al número de meses</li><li>Buscar computadoras que tengan 5 años de antigüedad: La fecha de compra contiene &#x3C;-60.</li></ul></td></tr><tr><td><code>^123</code></td><td><p>Encontrar los registros que contengan 123 al inicio del campo.<br></p><div data-gb-custom-block data-tag="hint" data-style="warning" class="hint hint-warning"><p>En algunos sistemas, debe escribir \^, la barra espaciadora y luego el primer carácter.</p></div></td></tr><tr><td><code>^Windows</code></td><td>Encontrar registros que contengan Windows server, Windows pro pero no con Windows.</td></tr><tr><td><code>123$</code></td><td>Encontrar los registros que contengan 123 al final del campo.</td></tr><tr><td><code>^123$</code></td><td><p>Encontrar registros que contengan únicamente el texto 123.</p><p><strong>Dos criterios de búsqueda vinculados por el operador <code>AND NOT</code></strong></p><p>Encontrar registros que no coincidan con un criterio (distinto de).</p><p><em><strong>La Entidad es « Root entity »</strong></em> <strong><code>AND NOT</code></strong> <em><strong>El tipo contiene « Laptop »</strong></em></p><p>Buscar todas las computadoras en la « Root entity » que no sean laptops.</p><p><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/gpJO73ztm5sVZPZoohk2/search_example.png" alt=""><br></p></td></tr><tr><td><code>[Año]-[Mes]-[Día]</code> <strong>(AAAA-MM-DD)</strong></td><td>Buscar por fecha.</td></tr><tr><td><code>\\</code></td><td>Por razones de seguridad, el operador <code>\\</code> no se puede utilizar.</td></tr></tbody></table>

***

## Exportar el resultado de una búsqueda

La exportación del resultado de la búsqueda en formatos de hoja de cálculo SLK o CSV, o en formato PDF, se puede realizar de dos formas diferentes:

* *Página actual* exporta únicamente los datos mostrados en la pantalla (por ejemplo, los primeros 10 resultados de 200).
* *Todas las páginas* exporta todos los resultados de la búsqueda.

También hay una opción para copiar los nombres de los resultados al portapapeles (Ej: Nombres de computadoras).

El formato SLK puede ser utilizado por una gran cantidad de software de hojas de cálculo. Los campos que sean demasiado largos se truncarán al usar software que no cumpla totalmente con los estándares. En este caso, es preferible utilizar las exportaciones en formato CSV.

Si los datos exportados en formato CSV se importan en el software Microsoft Excel, es posible que los caracteres con acento no se muestren correctamente. Este software parece tener problemas con los datos codificados en UTF-8.

Puede exportar los resultados de la búsqueda haciendo clic en el botón `Export` ubicado encima de la lista de resultados de búsqueda.

***

## Vistas de búsqueda

Hay dos vistas diferentes para los resultados de búsqueda en GLPI.

* Lista/Tabla: la vista predeterminada que muestra los resultados en una tabla con los nombres de los campo en la parte superior como encabezados y cada resultado como una fila.
* Mapa: muestra la ubicación de los resultados en un mapa.

Para cambiar a la vista de mapa, haga clic en el botón de alternancia de mapa encima de los resultados de búsqueda.

!!! info
    Si un tipo de elemento no tiene la capacidad de tener una ubicación, el botón de alternancia de la vista de mapa se ocultará.

***

## Uso de la vista de tabla

En la vista de tabla, tiene la opción de ordenar los resultados por cualquiera de los campos mostrados haciendo clic en los encabezados de columna correspondientes. Puede realizar un ordenamiento múltiple manteniendo presionadas las teclas `Ctrl` o `Command` (MacOS) mientras hace clic con el botón izquierdo en el encabezado de la columna. Hacer clic en los encabezados de las columnas varias veces alternará entre las direcciones de ordenamiento y eliminará el ordenamiento.

En la parte inferior de la tabla de resultados hay un menú desplegable que se puede usar para cambiar el número de resultados que se mostrarán en cada página. También hay controles de paginación que le permiten navegar entre las páginas de resultados de búsqueda y un indicador de su posición actual dentro de los resultados (Ej: Mostrando 1 a 20 de 30 filas).

***

## Realizar acciones masivas

Un sistema de acciones masivas está integrado en el motor de búsqueda. Permite realizar modificaciones masivas y ejecutar acciones en todos los elementos seleccionados. Algunos ejemplos de las acciones masivas disponibles (variarán según el tipo de elemento):

* *Enviar a la papelera*
* *Eliminar permanentemente*
* *Restaurar*
* *Conectar* / *Desconectar*
* *Instalar*
* *Actualizar*
* *Agregar un contrato*
* *Habilitar la información financiera y administrativa*
* *Agregar a la lista de transferencia*
* *Sincronizar*

Para usarlo, simplemente seleccione los elementos para los cuales desea realizar una acción y luego haga clic en el botón Acciones disponible en la parte superior e inferior de la lista. Luego, una vez seleccionado el tipo de acción, se presentan opciones opcionalmente, así como un botón de validación.

Los resultados de las acciones, así como los mensajes de información, se presentan al final de la ejecución de todas las acciones.

!!! info

    * Encontrará en los encabezados de la tabla (en la parte superior e inferior) una casilla de verificación que le permite seleccionar o deseleccionar todos los elementos de la lista.
    * Un sistema de acciones similar está disponible en ciertas listas presentes dentro de los propios objetos. El funcionamiento es idéntico al explicado aquí.

!!! warning
    La cantidad de elementos que se pueden manejar simultáneamente está limitada por los valores de `max_input_vars` o `suhosin.post.max_vars` en su configuración de PHP. Por lo tanto, es posible que reciba un mensaje que indique que las ediciones masivas están deshabilitadas. Solo necesita aumentar los valores de su configuración de PHP o reducir la cantidad de elementos mostrados.

***

## Búsqueda rápida

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/i9AzZvKKrh656eUjssay/quick_search.png" alt="Quick search box"></div>

Esta herramienta se encuentra en la esquina superior derecha de la pantalla de GLPI. Permite buscar dentro de elementos que incluyen, entre otros:

* Tickets
* Problema* Cambios
* Proyectos
* Computadoras
* Monitores
* Software
* Equipos de red
* Periféricos
* Impresoras
* Teléfonos
* Contactos
* Contactos
* Proveedores
* Documentos
* Presupuestos
* Licencias
* Usuarios
* Grupos

!!! info
    La búsqueda solo cubre las columnas que se muestran en la lista de cada tipo de elemento: sus columnas personales si ha definido algunas, de lo contrario las definidas por el administrador. Es equivalente a una búsqueda con el criterio **`Items seen`** en cada tipo de elemento.

#### Criterios aplicados por defecto

Para cada tipo de elemento, la búsqueda rápida utiliza la búsqueda predeterminada de ese tipo y le agrega el texto que escribió. Como resultado, no muestra necesariamente todos los elementos que contienen este texto.

Para los ticket, la búsqueda predeterminada es **`Status`** = **`Not solved`**, ordenada por **`Last update`** en orden descendente. Por lo tanto, los ticket resueltos y cerrados no se muestran.

También se aplican las siguientes reglas:

* si ha configurado una búsqueda guardada predeterminada para un tipo de elemento, sus criterios reemplazan la búsqueda predeterminada de este tipo;
* cualquier filtro predeterminado definido para este tipo de elemento siempre se agrega a los criterios;
* se muestran como máximo `10` resultados por tipo de elemento. Más allá de eso, el botón **`View all`** abre la lista completa de este tipo con los mismos criterios;
* la búsqueda rápida solo está disponible en la interfaz estándar.

!!! info
    Para encontrar todos los ticket que contengan un texto, incluidos los resueltos y cerrados:

    * haga clic en **`View all`** en el bloque de ticket, reemplace **`Not solved`** con **`All`** en el criterio **`Status`**, luego haga clic en **`Search`**;
    * o, si el botón no se muestra, vaya a **`Assistance`** > **`Tickets`** y realice la búsqueda con el criterio **`Status`** = **`All`**.

!!! tip
    **Consejo**

    Para que la búsqueda rápida siempre incluya los tickets resueltos y cerrados, establezca una búsqueda predeterminada en los tickets:

    1. Vaya a **`Assistance`** > **`Tickets`**, establezca únicamente el criterio **`Status`** = **`All`**, luego haga clic en **`Search`**;
    2. Haga clic en **`Save current search`** y asigne un nombre a la búsqueda;
    3. Haga clic en **`Show saved searches`** (encima de los resultados, a la izquierda);
    4. En el panel, pasa el cursor sobre la línea de búsqueda y haz clic en la estrella **`mark as default`**.

    Esta búsqueda predeterminada solo se aplica a tu cuenta. También se carga la primera vez que abres la lista de ticket.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fx6OCPMMTJ9zA1iVR6sLI%2Fsavedsearch-en-bordure.png?alt=media&amp;token=db2442c3-2028-4d1c-9c8f-c97403238b9b" alt=""><figcaption></figcaption></figure>


---