# Índice general de documentación

Vease el índice completo de la documentación en [llms.txt](https://help.glpi-project.org/llms.txt).

Las versiones en formato Markdown de las páginas de documentación están disponibles agregando `.md` a los URLs de página; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/dropdowns/others.md). Los agentes también pueden buscar y leer esta documentación a través del servidor MCP.

# Otros

!!! info
    Algunos plugins pueden proporcionar encabezados adicionales, que se pueden configurar en el mismo menú.


## Tipos

En cualquier caso, la lista es una lista plana de valores válidos para todas las entidades.

Permite definir el nombre del tipo de tab y puede traducirse.

## Modelos

En cualquier caso, la lista es una lista de valores planos válidos para todas las entidades.

Permite definir el nombre del modelo de la barra de tabs y puede traducirse.

## Máquinas virtuales

En cualquier caso, la lista es una lista de valores plana válida para todas las entidades.

Permite definir el nombre del modelo de virtualización o sistema o el nombre del estado de las máquinas virtuales.

Solo el estado de las máquinas virtuales puede traducirse.

## Encabezados de documento

Esta lista es jerárquica: cada elemento puede tener sub-elementos. Es válida para todas las entidades.

La barra de tabs *Document headings* lista los encabezados ya creados y permite agregar un nuevo uno.

## Tipos de documento

Esta lista es una lista plana de valores válidos para todas las entidades.

La aplicación ofrece varios tipos por defecto, pero se puede agregar más proporcionando la siguiente información:

* el nombre del tipo de documento
* la extensión, por ejemplo: `.txt` o `.pdf`; el detectado de los documentos que pueden ser agregados se basa en esta información
* el nombre del archivo deseado para el icono del documento (Coloque los archivos de iconos en la carpeta pics/icones bajo la raíz de instalación de GLPI)
* el tipo MIME si es necesario
* la autorización para descargar este tipo de archivo (sí o no)

!!! info
    El tipo de documento puede ser una expresión regular. Esto permite, por ejemplo, autorizar a definir un conjunto de documentos FILENAME.XXXXYYY donde XXXX es un número y YYYY el día del año actual fiscal. En este caso la expresión regular podría ser /\[0-9]+/ para indicar cualquier extensión compuesta exclusivamente de números.


**Categorías de la base de conocimiento**

Esta lista es jerárquica: cada elemento puede tener sub-elementos, lo que facilita la navegación y la búsqueda. Puede ser delegada por entidad.

En el registro de una categoría en la base de conocimiento, además del nombre de la categoría, se encuentra información sobre la categoría de padre (como hijo de) y si la categoría puede ser visible para sub-entidades.

**Categorías de la base de conocimiento**

La lista de tablas muestra las sub-categorías ya creadas y permite agregar una nueva.

## Sistemas operativos

En cualquier título, la lista es una lista de valores planos válidos para todas las entidades.

Solo los fuentes de actualización pueden traducirse.

## Redes

Todas las listas en esta parte son listas de valores planos.

Las interfaces de red, el firmware y las redes son válidas para todas las entidades.

Los sockets de red, los dominios y las VLANs se pueden delegar por entidad con o sin visibilidad de sub-entidad.

## Categorías de software

Esta lista es jerárquica: cada elemento puede tener sub-elementos. Los valores están definidos para todas las entidades.

La tabla de categorías de software muestra las subcategorías y permite agregar una nueva.

## Títulos de usuario

Las listas en esta parte son listas de valores planos válidos para todas las entidades.

## Críticas LDAP

Esta lista es una lista de valores planos válidos para todas las entidades.

También se puede agregar un criterio LDAP particular.

## Valores ignorados para la unicidad

Esta lista es una lista de valores planos que pueden ser delegadas por entidad y aplicables o no a la sub-entidad.

Se puede indicar, para cada tipo de objeto, los valores que no deben tomarse en cuenta cuando se verifica la unicidad de un objeto en la base de datos.

Por ejemplo, no utilizar el número serial genérico "To Be Filled By OEM" para verificar si un ordenador ya existe en GLPI.

## Almacenamiento de campos del login en la solicitud HTTP

La lista es una lista de valores planos válidos para todas las entidades.


---
 
Nota: No se ha traducido ninguna instrucción como texto, y se ha mantenido el significado original. Se han respetado los marcadores ZXQ...QXZ exactamente.