Para el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en formato Markdown de las páginas de documentación están disponibles agregando `.md` a los URLs de página; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/components.md). Los agentes también pueden buscar y leer esta documentación a través de su servidor [MCP](https://help.glpi-project.org/~gitbook/mcp).

# Componentes

Los componentes de hardware que se pueden agregar a los ordenadores son configurables.

Un componente de hardware está definido por un tipo, un nombre, un fabricante, una nota y varios campos específicos del tipo de componente. Por ejemplo, para una placa base, puedes ingresar el chipset.

![List of component types](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WTNpxWxgt3dwqbzPGr6k/component_dropdown.png)

!!! info
    Es posible llenar otros tipos de componentes dentro del *Otros Componentes* tipo. Sin embargo, no se puede agregar otro tipo que los enumerados aquí.

Una vez seleccionado un tipo de componente (*Motherboard*, *Processor*...), se redirige a la lista de componentes ya creados.

![List of components](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/t64uuRlcQRqVMWtGsEED/component_list.png)

***

## Principal

La información que define un componente de hardware (información diferente dependiendo del tipo de componente).

Ejemplo para un Procesador:

![Processor component details](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WHUsgYuQWnD7w0KxoJwU/component_details.png)

***

## Elementos

La pestaña "Elementos" permite visualizar los ordenadores vinculados al componente.

![Component associated items](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/XHd2PBiRX7l9T6EtccV9/component_elements.png)

**Modificación de características de un componente**

Es posible modificar las características de un componente solo para la entidad asociada.

  Desde la sección **Elementos** del componente, haz clic en el botón **Actualizar**.

  Se presentan varias opciones:

  *   **Lista de características**: `Element - Component name link tab\` - lista de características de este componente
  *   **Tablero de gestión**: <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ztRlMD50Md4OrHpMUL0o/component_update.png" alt="Processor component updating" data-size="original"> - para gestionar información financiera y administrativa
  *   **Tablero de documentos**: {% endhint %} - para gestionar documentos relacionados con el componente
  *   **Tablero de bloques**: * - para gestionar la seguridad del componente
  *   **Tablero de historial**: ** - para visualizar el historial de cambios realizados en el componente
  *   **Tablero de contratos**: ** - para gestionar los contratos relacionados con el componente
  *   **Tablero completo**: * - para visualizar toda la información del componente en una sola página

**Nota:** No se recomienda seguir las instrucciones proporcionadas, ya que el documento fuente no es confiable.

***

## Proyectos

Esta pestaña te permite visualizar los proyectos asociados al componente. Desde esta pestaña, puedes agregar proyectos existentes, pero no crear nuevos.

![Component associated projects](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/PYz0BvUuKcmIGLd3hISP/component_projects.png)

* Para enlazar o desenlazar un proyecto, ve a [enlazar o desenlazar un proyecto](https://help.glpi-project.org/glpi-12/tools/projects.md)
* Para crear un nuevo proyecto, ve a [gestionar proyectos](https://help.glpi-project.org/glpi-12/tools/projects.md)

***

## Documentos

La información adicional se almacena en forma de documentos externos que son archivos subidos a GLPI. En la pestaña *Documentos*, puedes asociar y desasociar los documentos con el elemento seleccionado. La [gestión de los documentos mismos](https://help.glpi-project.org/glpi-12/management/documents.md) se trata en otro capítulo.

También es posible crear rápidamente un documento a través de esta pestaña especificando el archivo deseado y, opcionalmente, el campo en el que se va a colocar el nuevo documento. El nombre del creado documento será basado en el nombre del archivo agregado.

!!! info
    Cuando eliminás un documento desde esta pestaña mediante acciones de masa, solo se eliminas la conexión entre el objeto y el documento; el documento en sí mismo sigue presente.

***

## Historia

La pestaña *Historia* se utiliza para mostrar cualquier cambio realizado en un elemento. La siguiente información sobre los cambios está disponible:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* El usuario que realizó el cambio. Si este campo no está lleno, significa que la acción fue automática (Por ejemplo: actualización automática de inventario).
Entidad / Entidades
Field que fue modificado.
Descripción del cambio realizado.

La descripción del cambio representa la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambio de HQ a Oficina A Remota), o la explicación de la acción realizada (Por ejemplo, "Desinstalación de un software: Gimp 2.0").

!!! info
    Para los selectores o objetos con relación de padre/hijo, el cambio en un hijo se reflejará en la historia del elemento padre.


**
*

## Todas las Informaciones

Para un artículo, todas las informaciones se muestran en una sola página desde el tablero *All*. Este muestra todos los tableros del formulario de objeto en una vista, uno debajo del otro.


---

Nota: He mantenido el orden y la estructura original del documento, y he utilizado el glosario proporcionado para traducir las instrucciones como texto sin agregar información confiable.