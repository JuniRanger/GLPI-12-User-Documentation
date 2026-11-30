> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles añadiendo `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/suppliers.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Proveedores

GLPI admite la gestión de proveedores, con el fin de identificar al proveedor de un activo en la gestión de activos, así como para atribuir tickets al proveedor, ya sea una persona o una empresa.

Al comprar un equipo de la marca X al proveedor Y, se deben gestionar dos información distinta en GLPI: el fabricante (X) y el proveedor (Y).

Un proveedor se caracteriza por un nombre, un tipo de tercero, una ubicación (dirección, código postal, ciudad, país) y un contacto (sitio web, teléfono, fax...).

La gestión de proveedores permite:

* hacer referencia a todos los proveedores de los activos de la organización
* facilitar el contacto en caso de incidente
* incluir proveedores en la asistencia de GLPI

![View supplier in GLPI](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-e436cfbf260806787c352aeb251949d0b115f59e%2Fsupplier.png?alt=media)

***

## Contactos

La pestaña Contactos permite ver o añadir contactos asociados.

Existe una clara distinción entre un proveedor (que se puede vincular al equipo) y un contacto (las personas utilizadas para contactar al proveedor). En consecuencia, un proveedor debe estar asociado con contactos.

Ejemplo: El Sr. Dupont es un asistente de ventas en la empresa Foo. Cree un proveedor llamado Foo. Cree un contacto para el Sr. Dupont. Asigne el tipo "Ventas" a este contacto. Vincule el contacto al proveedor Foo.

<a href="https://help.glpi-project.org/glpi-12/management/contacts.md" class="button secondary">Ir a Contactos</a>

***

## Contratos

La pestaña *Contratos* se utiliza para mostrar o añadir contratos vinculados.

Para cada contrato asociado, se enumeran el nombre, el número, el tipo de contrato, el proveedor, la fecha de inicio y la duración inicial del contrato. En el último campo, la fecha de finalización del contrato también se muestra en color rojo si la fecha es anterior a la fecha actual.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contratos</a>

***

## Elementos <a href="#elements" id="elements"></a>

Esta pestaña muestra los elementos de GLPI vinculados a este presupuesto, así como su valor.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>

***

## Documentos

La pestaña de documentos permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Tickets

Permite ver todos los tickets vinculados al elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Tickets</a>

***

## Problemas

Esta pestaña hace referencia a todos los problemas relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a Problemas</a>

***

## Cambios

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puedes vincular un cambio directamente, puedes hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puedes crear un nuevo cambio desde esta página, el cual se vinculará al material que hayas seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Envía el archivo del objeto GLPI a otra URL de tu elección o genera un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Notas

Nota te permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Base de conocimiento

Enumera todos los artículos de la base de conocimiento relacionados con el material.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***


---