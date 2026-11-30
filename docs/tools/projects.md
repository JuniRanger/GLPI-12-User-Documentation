[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tools/projects.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Proyectos

La gestión de proyectos en GLPI permite seguir completamente el progreso de un proyecto, creando tareas y formando equipos; los proyectos pueden vincularse opcionalmente a [cambio](https://help.glpi-project.org/glpi-12/assistance/changes.md).

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-2ad64f983a86baf5581917be6549d8ae2c8ba9dc%2Fview-projects.png?alt=media" alt=""><figcaption><p>Vista global del proyecto</p></figcaption></figure>

Un proyecto de GLPI permite:

* definir las tareas asociadas al proyecto y hacer un seguimiento de su progreso;
* crear equipos para un proyecto y sus tareas;
* desencadenar proyectos secundarios dentro del proyecto;
* utilizando el método Kanban;
* asignar costos;
* Enlazando con elementos de GLPI relacionados con ITIL.

Un proyecto puede ser jerárquico, por lo que un proyecto puede tener sub-proyectos.

Un proyecto se caracteriza por nombre, código, estado, tipo, fechas provisionales y reales, y porcentaje de avance.

Diferentes equipos de gestión pueden estar compuestos por usuarios, grupos, proveedores y contactos.

La gestión de proyectos se basa en dos tipos de elementos: proyecto y tarea del proyecto.

***

![Project's tasks](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-88eb41e37b10d2c3c6c068061ba8cc202341f4c0%2Ftask.png?alt=media)Tareas del proyecto

Esta pestaña permite agregar nuevas tareas al proyecto. También muestra las tareas ya definidas, con para cada tarea su nombre, tipo, estado, fechas de inicio y fin planificadas, fechas de inicio y fin reales, porcentaje completado y el nombre de la tarea padre.

<a href="https://help.glpi-project.org/glpi-12/tools/tabs/project-tasks.md" class="button secondary">

</a>Ir a tareas del proyecto## 

![Project's team](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-7fcb652bdb21986250ad8390ce034707a34661d3%2Fproject-team.png?alt=media)**

## Equipo del proyecto

Esta pestaña permite agregar nuevos miembros al equipo del proyecto, siendo este miembro un contacto, un proveedor o un grupo. También muestra los miembros del equipo del proyecto, junto con el tipo de cada uno.

*

`As child of`**

## Proyecto

Esta pestaña muestra los subproyectos del proyecto. Un subproyecto se define de la misma manera que un proyecto, siendo la única diferencia que el campo * está definido.

![A project's sub-projects](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-a12832f1554580cbbf07dd119b16e5556241a6dd%2Fprojects.png?alt=media)

***

## Kanban

Esta pestaña proporciona una interfaz para utilizar el método Kanban.

![Kanban interface in GLPI](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f6349c15bbd8e43180a59b1574337f24ed05481a%2Fkanban.png?alt=media)

<a href="https://help.glpi-project.org/glpi-12/tools/tabs/kanban.md" class="button secondary">Ir a Kanban</a>

***

## Costos

Los costos se pueden asociar a proyectos; los costos de los tickets asociados a las tareas del proyecto se sumarán a estos costos.

<a href="https://help.glpi-project.org/glpi-12/tabs/cost.md" class="button secondary">Ir a Costos</a>

***

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Objetos de ITIL

Esta pestaña permite adjuntar objetos de ITIL de GLPI al proyecto: tickets, problemas y cambios. También es posible crear estos objetos directamente desde esta pestaña.

</a>Vaya a Objetos de ITIL## 

***

## Documentos

La pestaña "Documentos" le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento que ya esté en GLPI o añadir uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Contratos

GLPI ofrece soporte para la gestión de contratos, con el fin de gestionar tipos de contratos como préstamos, mantenimiento, soporte...

La gestión de contratos permite:

* realizar un inventario de todos los contratos relacionados con los activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y cumplir con la renovación del contrato.

<a href="https://help.glpi-project.org/glpi-12/management/contract.md" class="button secondary">Ir a Contratos</a>

***

## Notas

El *Notas* El campo de texto permite almacenar información adicional de forma gratuita. Las notas se muestran en el orden de su creación. También puede añadir un documento.

***

## Historia

El *Historia* El indicador se utiliza para mostrar cualquier cambio realizado en un elemento. La siguiente información sobre los cambios está disponible:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
{% hint style="info" %}Usuario que realizó el cambio. Si este campo no está completado, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
*  Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa la diferencia entre el valor antiguo y el nuevo (por ejemplo, en el campo de ubicación: "Cambiar la sede principal por la oficina remota A"), o la explicación de la acción que se llevó a cabo (por ejemplo: "Desinstalación de un software: "Gimp 2.0").

*
Para los menús desplegables o los objetos con una relación padre/hijo, la modificación de un elemento hijo se mostrará en el historial del elemento padre.
{% endhint %}

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde *Todo* tab. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.