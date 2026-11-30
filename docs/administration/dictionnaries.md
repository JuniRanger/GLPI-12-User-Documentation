> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/dictionnaries.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Diccionarios

Los diccionarios permiten modificar datos ya existentes en GLPI o datos nuevos con el fin de agrupar datos redundantes.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-dca261f8301ecd570f6c05ccb896786d76896af5%2Fdictionnaires-en.png?alt=media" alt=""><figcaption><p>Vista de los diversos diccionarios</p></figcaption></figure>

Los diccionarios se basan en el [motor de reglas](broken://pages/TCjVpW3j6tXwun8OxcS5) de GLPI y están disponibles para algunos tipos de elementos (software, proveedores, menús desplegables). Las reglas asociadas con un diccionario modificarán los valores que se insertan de forma manual o automática a través de una herramienta de inventario o mediante complementos (por ejemplo, el inyector de archivos CSV).

***

## Importación, exportación y duplicación

La exportación, importación y duplicación están disponibles para diccionarios o reglas. Estas operaciones se pueden realizar de forma global desde la página principal del diccionario o por lotes utilizando acciones masivas desde los resultados de búsqueda del diccionario. Estas funcionalidades son útiles, por ejemplo, al migrar reglas de un entorno de preproducción a uno de producción.

!!! info
    la exportación o importación utiliza un formato de archivo XML

***

## Configurar diccionarios de datos

Un diccionario funciona de la siguiente manera:

1. los datos que se van a agregar ingresan al diccionario;
2. el motor de reglas ejecuta todas las reglas que se aplican a este tipo de datos y se detiene en la primera regla que coincida;
3. Los datos modificados son devueltos por el diccionario e insertados en la base de datos.

El botón *Replay the dictionary rules* (bajo la lista de reglas del diccionario) permite volver a aplicar las reglas sobre los datos que ya existen en la base de datos.

!!! warning
    si la base de datos es grande, el parámetro **`memory_limit`** en el archivo de configuración de PHP debe ajustarse cuidadosamente: el procesamiento por parte de un diccionario puede ser pesado.

!!! tip

    * se recomienda encarecidamente aplicar las reglas en una base de datos de prueba y respaldar la base de datos antes del lanzamiento en producción del diccionario o antes de insertar nuevas reglas.
    * hay un script disponible en el directorio *scripts* de la instalación de GLPI, llamado **`compute_dictionnary.php`**, que permite iniciar el procesamiento del diccionario en modo de línea de comandos; esto permite evitar los problemas de límite de ejecución y proporciona una aceleración significativa.

***

## Diccionarios globales

### Software

El diccionario de software modifica los datos del software (nombre, versión, fabricante) para completar o fusionar los programas de software. Se utiliza para hacer más coherente el software equivalente cuyo nombre no es idéntico (por ejemplo, PowerShell 7.3.4.0 y PowerShell x64 7.3.13.0) o para añadir un fabricante si este no está presente.

Este diccionario también permite redirigir la creación de un software o de un conjunto de software en una Entidad dada, eligiendo la acción *Entity* y seleccionando la Entidad en la cual crear el software. Esta funcionalidad también se puede utilizar con la opción general *Entity for software* disponible en la configuración de la Entidad.

!!! info
    para una gestión óptima del software y las licencias en un entorno de múltiples Entidades, es posible utilizar el diccionario de software simultáneamente con el software visible en las subentidades y, por lo tanto, utilizar la funcionalidad de agrupación.

!!! warning
    el uso de la acción *Add regexp result* en una versión debe realizarse con el máximo cuidado; de hecho, esta acción solo se toma en cuenta al importar datos provenientes de una herramienta de inventario y se ignorará al volver a aplicar el diccionario en una base de datos existente.

El siguiente ejemplo muestra la progresión de la versión del software PowerShell:

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-36eff14d4cc72678fa1ceaac138954f97d04f738%2Fdictionnaire-powershell-before.png?alt=media" alt=""><figcaption></figcaption></figure>

La siguiente imagen describe los criterios para agrupar versiones de PowerShell. Los criterios se combinan mediante el operador lógico AND.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-a7a8ed3baedcacd63aa5a26f09dc317456824cfd%2Fdictionnaire-powershell-criteria.png?alt=media" alt="images/criteriaMozilla.png"><figcaption><p>Criteria for grouping PowserShell versions</p></figcaption></figure>

La siguiente imagen describe las acciones asociadas con la agrupación de versiones de PowerShell.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-5271d1f0fc1d3d7f565012804e3bdbad4e97749a%2Fdictionnaire-powershell-action-en.png?alt=media" alt="images/actionMozilla.png"><figcaption><p>Criterios para agrupar versiones de PowerShell</p></figcaption></figure>

La siguiente imagen muestra el resultado de agrupar las versiones de PowerShell

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-a2c898840c257fd47cf61e0c50a14ef1b75dd926%2Fdictionnaire-powershell-after.png?alt=media" alt="images/resultMozilla.png"><figcaption><p>Resultado de agrupar versiones de PowerShell</p></figcaption></figure>

#### Fabricante

Este diccionario permite agrupar bajo un nombre único los nombres de fabricantes provenientes de una herramienta de inventario bajo diferentes formas.

!!! info
    **¡Ejemplo para la agrupación de fabricantes, poco claro!**

    regrouper les fabricants . Sun\_Microsystems . Sun Microsystems, Inc. for the OpenOffice.org-Community . Sun Microsystems, Inc. . Sun Microsystems, Inc sous le nom Sun Microsystems.

#### Impresoras

Este diccionario permite modificar la información de las impresoras según el fabricante y/o el nombre. Es posible rechazar una importación (por ejemplo, nombre de impresora que comienza con `//`), agrupar impresoras bajo el mismo nombre, asignar un fabricante o forzar el tipo de gestión (global o unitaria).

### Listas desplegables

Este diccionario permite modificar las listas desplegables relacionadas con el inventario: tipos y modelos de elementos, sistema operativo, versión y Service Pack.

#### Modelos

Los criterios posibles son el fabricante y el modelo del elemento.

!!! info
    **Ejemplo: transformar número técnico en nombre de modelo comercial**

    A menudo las herramientas de inventario extraen el número técnico del modelo, lo cual es irrelevante para el usuario. Este ejemplo permite extraer el nombre del modelo comercial manteniendo el número técnico, el cual puede ser necesario en caso de solicitar la intervención de un proveedor.

    ![](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-b769ae1f5bba499efcd3cfbcf243a0e7164ef483%2Fdictionnaire-modele-critere-en.png?alt=media)<br>

    <img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-b796d42821ada9a572a864337ef4d1dc7a74d743%2Fdictionnaire-modele-action-en.png?alt=media" alt="" data-size="original">

    El resultado obtenido será por ejemplo: Dell PowerEdge R260 E86S (E86S001)

#### Tipos

El único criterio posible es el tipo de elemento.

!!! info
    **Ejemplo: armonizar nombres de periféricos**

    <img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f096cad5613b3fc321edc64df300c3cfe9f790cd%2Fdictionnaire-peripheral-criteria.png?alt=media" alt="Example of dictionary on peripheral type: rule" data-size="original">\
    \
    ![](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-22ce1244ba0aac4ecf5ea5932e62406df1200295%2Fdictionnaire-peripheral-action.png?alt=media)

#### Sistemas operativos

Dependiendo del diccionario elegido, el criterio se basará en el sistema operativo en sí, en el service pack del sistema operativo o en la versión del sistema operativo.


---