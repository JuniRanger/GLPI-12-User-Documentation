> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/cartridges.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Cartuchos

Esta funcionalidad del módulo `Asset` permite crear modelos de cartuchos y sus correspondientes cartuchos.

![general view cartridge](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-84307887be374267bf92131ee0c9f13b89794b94%2Fcartridges.png?alt=media)

En un formulario de cartucho, está disponible la siguiente información:

* Nombre
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Tipo de cartucho](https://help.glpi-project.org/glpi-12/tabs/common_fields/asset_type.md)
* [Referencia](https://help.glpi-project.org/glpi-12/tabs/common_fields/reference.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Grupo a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* [Umbral de alerta](https://help.glpi-project.org/glpi-12/tabs/common_fields/alert_threshold.md)
* [Stock objetivo](https://help.glpi-project.org/glpi-12/tabs/common_fields/stock_target.md)
* [Imágenes](https://help.glpi-project.org/glpi-12/tabs/common_fields/pictures.md)

***

## Cartuchos

Los cartuchos permiten agregar tantos cartuchos como sea necesario según el modelo. También es posible agregar varios cartuchos a la vez.

<a href="https://help.glpi-project.org/glpi-12/assets/cartridges.md" class="button secondary">Ir a Cartuchos</a>

***

## Modelos de impresora

El modelo de impresora permite compartir cartuchos entre varios modelos de impresora compatibles

<a href="https://help.glpi-project.org/glpi-12/tabs/printer_models.md" class="button secondary">Ir a Modelo de impresora</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña "Gestión" del formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo de objeto de GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está completado, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***


---