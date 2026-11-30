> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/consumables.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Consumibles

Los consumibles son elementos relacionados con recursos o suministros destinados a ser utilizados, prestados o confiados como parte de las operaciones de mantenimiento o el funcionamiento diario de un parque informático. Estos consumibles generalmente incluyen artículos como memorias USB, cables HDMI o piezas de repuesto para hardware.

Además de las [acciones comunes](https://help.glpi-project.org/glpi-12/overview/actions.md), algunas acciones son específicas de los consumibles:

* [Agregar nuevos consumibles a un modelo](#add-consumables-model) ;
* Listar consumibles asignados: El botón de menú *Resumen* permite ver un resumen de los consumibles asignados

En un formulario de consumible, se encuentra disponible la siguiente información:

!!! info
    Los consumibles no pueden ser gestionados por el agente o el inventario automático

![Global view consumables](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-939e147dc754636e0869c12d276bf865f082604b%2FConsumables.png?alt=media)

* Nombre
* [Tipo de consumible](https://help.glpi-project.org/glpi-12/tabs/consumable_type.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Grupo a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* [Imagen](https://help.glpi-project.org/glpi-12/tabs/common_fields/pictures.md)
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Referencia](https://help.glpi-project.org/glpi-12/tabs/common_fields/reference.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md)
* [Umbral de alerta](https://help.glpi-project.org/glpi-12/tabs/common_fields/alert_threshold.md)
* [Stock objetivo](https://help.glpi-project.org/glpi-12/tabs/common_fields/stock_target.md)

***

## Consumibles

En la pestaña Consumibles, puede administrar las cantidades de consumibles, asignarlos a usuarios/grupos, devolverlos al stock, etc.

<a href="https://help.glpi-project.org/glpi-12/tabs/consumables.md" class="button secondary">Ir a Consumibles</a>

***

## Administración

Gestión de información financiera y administrativa, esta información es visible en la pestaña 'Administración' en el formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo del objeto GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

El *History* tab se utiliza para mostrar cualquier cambio realizado en un elemento. La siguiente información sobre los cambios está disponible:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó de forma automática (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Change HQ to Remote Office A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## All Information

Para un elemento, toda la información se muestra en una página desde el *All* tab. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***


---