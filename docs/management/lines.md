> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/lines.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Líneas telefónicas

La gestión de líneas telefónicas en GLPI permite:

* Crear un inventario de todas las líneas telefónicas de la organización;
* Seguir la información de cada línea telefónica;
* Incluir las líneas telefónicas en la gestión financiera de GLPI.

![A phone line in GLPI](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/aUIBO90sS83LQcVGgyo6/lines.png)

## Campos básicos

* Nombre
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* Tipo de línea:
  * Puede agregar un tipo de línea existente o agregar uno nuevo haciendo clic en +.

## Campos específicos

* **Número de la persona que llama** : número de teléfono asociado a la línea
* **Nombre de la persona que llama** : usuario asociado a la línea
* **Operador de línea** :
  * Puede agregar un operador existente o agregar uno nuevo haciendo clic en +.

***

## Elementos

La pestaña Elementos se utiliza para mostrar o agregar activos vinculados.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña "Gestión" del formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Gestión</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de administrar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* inventariar todos los contratos relacionados con los Activos de la organización* integrar contratos en la gestión financiera de GLPI* anticipar y dar seguimiento a la renovación de contratos.

<a href="https://help.glpi-project.org/glpi-12/management/contract.md" class="button secondary">Ir a Contratos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivo a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="https://help.glpi-project.org/glpi-12/tabs/notes.md" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está completo, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática del inventario).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor anterior y el nuevo (por ejemplo, con el campo de ubicación: Cambio de Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---