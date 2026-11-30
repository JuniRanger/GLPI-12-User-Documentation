> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/databases.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Bases de datos

Bases de datos enumera las bases de datos descubiertas por el inventario automático y aquellas ingresadas manualmente.

![General view databases](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/wtmQb49cf39X9o2Xw0vx/databases-view.png)

Las bases de datos se pueden agrupar en [instancias](https://help.glpi-project.org/glpi-12/management/tabs/database_instances.md). Una instancia agrupa todas las bases de datos recuperadas del mismo servidor (por ejemplo, todas las bases de datos en una instancia de MySQL). Estos datos también se pueden recuperar mediante el inventario automático o ingresarse manualmente.

## Base de datos

![Edit database](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/MpJhxhdfoFdqkQ1sJ1Ja/databases-edit.png)

* **Nombre**
* **Activo** : Sí/No
* **Instancia de base de datos** : determina la instancia de base de datos
* **Tamaño (Mio)**
* **Tiene respaldo**: Sí/No
* **Fecha del último respaldo**: *date*

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña "Gestión" en el formulario del software.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Gestión</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/management/documents.md" class="button secondary">Ir a documento</a>

***

## Base de conocimiento

Muestra una lista de todos los artículos de la base de conocimiento relacionados con el elemento.

<a href="broken://pages/Le2REeDoRuGCsmTltnGU" class="button secondary">Ir a Base de conocimiento</a>

***

## Tickets

Ver todos los tickets vinculados al software

<a href="https://help.glpi-project.org/glpi-12/assistance/tickets.md" class="button secondary">Ir a Tickets</a>

***

## Problema

Esta pestaña se refiere a todos los problemas relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/assistance/problems.md" class="button secondary">Ir a Problemas</a>

***

## Cambio

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puede vincular un cambio directamente, puede hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puede crear un nuevo cambio desde esta página, el cual se vinculará al material que haya seleccionado.

<a href="https://help.glpi-project.org/glpi-12/assistance/changes.md" class="button secondary">Ir a Cambios</a>

***

## Notas

Las notas te permiten agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Dominios

Puedes adjuntar dominios a tu computadora. Los dominios también están vinculados a otros objetos como registros, Problemas, etc.

<a href="https://help.glpi-project.org/glpi-12/management/domains.md" class="button secondary">Ir a Dominios</a>

***

## Aplicaciones

Las aplicaciones incluyen todas las aplicaciones de negocio gestionadas dentro de GLPI. Se pueden vincular a otro objeto de GLPI (computadora, aplicación, etc.), así como a otra aplicación.

<a href="https://help.glpi-project.org/glpi-12/management/appliance.md" class="button secondary">Ir a Aplicaciones</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del Cambio.
* Fecha y hora en que se realizó el Cambio.
* Usuario que realizó el Cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática del inventario).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor anterior y el nuevo (por ejemplo, con el campo de ubicación: Cambio de Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un elemento hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***


---