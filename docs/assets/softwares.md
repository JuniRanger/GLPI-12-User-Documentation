> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/softwares.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Software

GLPI permite la gestión de software y sus versiones, así como de licencias, asociadas o no a las versiones de software.

De forma predeterminada, un software está asociado a una Entidad.

La gestión financiera se realiza a nivel de las licencias; la gestión financiera a nivel de software es solo un modelo para las licencias asociadas a dicho software.

El software se puede importar automáticamente utilizando una herramienta de inventario de terceros; en este caso, se puede utilizar un diccionario para filtrar o limpiar los datos de importación (consulte [Configurar diccionarios de datos](https://help.glpi-project.org/glpi-12/administration/dictionnaries.md)). Los diccionarios se gestionan desde la opción de menú **Administración > Diccionarios**).

Se recomienda crear primero el software sin un número de versión en el nombre, luego crear las versiones y, por último, crear las licencias.

!!! info
    En el modo multientidad, la lista de software puede volverse larga rápidamente debido a entradas duplicadas (un software por Entidad). Un enfoque mejor puede consistir en agrupar el software idéntico en la misma Entidad (consulte la pestaña *Agrupación* a continuación) y, luego, hacer recursivos los elementos que se puedan hacer recursivos.

Es posible utilizar [plantillas con software](https://help.glpi-project.org/glpi-12/overview/template-management-in-glpi.md).

![module assets - software](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-5d00957f4e47f89fbc643ebb9c1bb74a3e403afc%2Fsoftware.png?alt=media)

!!! tip
    Tenga en cuenta que si modifica un campo manualmente, se considerará bloqueado. Esto evitará que sea modificado la próxima vez que se cargue el inventario automático.

    Para obtener más información, consulte [bloqueo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/broken-reference/README.md)

* Nombre
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico encargado](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Grupo a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* [Imágenes](https://help.glpi-project.org/glpi-12/tabs/common_fields/pictures.md)

Algunos campos son específicos en el formulario de software:

* **Actualización de** es información, sin procesamiento asociado, que indica si el software es una actualización de otro software
* **Categoría de software** permite agrupar el software en la lista de software de un activo
* **Asociable a un ticket** define si el software se puede ver en la lista desplegable "Hardware" de un ticket

***

## Análisis de impacto

Permite elaborar un diagrama de infraestructura, mostrando las dependencias e impactos en caso de pérdida de equipos. Este se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir a Análisis de impacto</a>

***

## Versiones

Una versión de un software es el elemento que se puede instalar en un activo; consulte también la pestaña [Instalaciones](https://help.glpi-project.org/glpi-12/tabs/software.md).

La vista principal enumera el número de instalaciones de la versión.

* **Nombre**: el número de versión
* **Estado**: en las recomendaciones de ITIL, permite seguir la DSL (biblioteca que almacena las versiones autorizadas)
* **Sistema operativo**: el sistema operativo en el que se ejecuta esta versión de software
* **Resumen**: descripción general de las instalaciones y Entidades en las que está instalado el software
* **Instalaciones**: el número de instalaciones de la versión
* **Historial**: historial de los eventos
* **Todos**: todos los elementos anteriores

***

## Licencias

Las licencias desempeñan un papel importante en la gestión del software utilizado en una organización. Permiten administrar los derechos de uso de software, saber quién está usando una licencia, cuántas están disponibles y cuántas se están utilizando. GLPI permite asociar costos a las licencias, lo que facilita la gestión presupuestaria. Las licencias se pueden vincular a equipos (computadoras, servidores, etc.) o a usuarios específicos, para saber quién está usando qué. También es posible configurar alertas de caducidad.

Estos son los campos disponibles en esta pestaña:

* Nombre
* Número de serie
* Número
* Elementos afectados
* Tipo
* Versión de compra
* Versión en uso
* Expiración
* Estado

<a href="https://help.glpi-project.org/glpi-12/management/licenses.md" class="button secondary">Ir a Licencias</a>

***

## Instalaciones

La instalación de un software en una computadora se visualiza a través de una versión y se puede consultar en un formulario de software (lista de computadoras que tienen al menos una versión instalada), en un formulario de versión (computadoras que tienen esta versión instalada) y finalmente en un formulario de computadora (lista de versiones del software instalado, ordenadas por categoría).

!!! info

    * La columna `license` se llena únicamente cuando la licencia está asignada a la computadora en cuestión
    * La visualización inicial de las diferentes categorías depende de las preferencias del usuario. Consulte [administrar preferencias](broken://pages/LOLrF1HdlNWsNH0Z0kPj)

Hay dos opciones disponibles en la lista de instalaciones de software en una computadora. Encima de la lista, **Instalar** permite instalar manualmente una versión de un software en la computadora, seleccionando primero el software y su versión; si hay una licencia asociada con este software, la versión de uso de la licencia se selecciona automáticamente.

Para **Desinstalar** una versión de un software, se deben usar acciones masivas: primero seleccione las versiones que se van a desinstalar, luego seleccione **Eliminar definitivamente**. Si una licencia está asignada a la computadora, permanece asignada, pero su versión de uso se borra.

Después de la lista de versiones instaladas, se muestra la lista de licencias asignadas pero no instaladas. Es posible agregar una nueva licencia a la computadora. Las acciones masivas permiten, mediante la acción **Instalar**, instalar una versión de uso de las licencias seleccionadas.

<a href="https://help.glpi-project.org/glpi-12/tabs/software.md" class="button secondary">Ir a Instalaciones</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña 'Gestión' en el formulario del software.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Gestión</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/management/documents.md" class="button secondary">Ir a documento</a>

***

## Base de conocimiento

Muestra todos los artículos de la base de conocimiento relacionados con el ítem.

<a href="broken://pages/Le2REeDoRuGCsmTltnGU" class="button secondary">Ir a la Base de conocimiento</a>

***

## Tickets

Ver todos los tickets vinculados al software

<a href="https://help.glpi-project.org/glpi-12/assistance/tickets.md" class="button secondary">Ir a Tickets</a>

***

## Problemas

Esta pestaña se refiere a todos los problemas relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/assistance/problems.md" class="button secondary">Ir a Problemas</a>

***

## Cambio

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puedes vincular un cambio directamente, puedes hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puedes crear un nuevo cambio desde esta página, el cual se vinculará al material que hayas seleccionado.

<a href="https://help.glpi-project.org/glpi-12/assistance/changes.md" class="button secondary">Ir a Cambios</a>

***

## Proyectos

Esta pestaña enumera todos los proyectos vinculados al software. Aquí solo puedes agregar un proyecto que ya exista.

<a href="https://help.glpi-project.org/glpi-12/tools/projects.md" class="button secondary">Ir a Proyectos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Envía el archivo de objeto de GLPI a otra URL de tu elección, o genera un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/setup/external_links.md" class="button secondary">Ir a Enlaces externos</a>

***

## Notas

Nota te permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Reservas

La pestaña de reservas le permite reservar equipos, ver el calendario de reservas o cancelar la posibilidad de reservar este equipo. De forma predeterminada, los equipos no se pueden reservar; primero debe autorizar esta acción manualmente.

<a href="https://help.glpi-project.org/glpi-12/tools/reservations.md" class="button secondary">Ir a Reservas</a>

***

## Dominios

Puede adjuntar Dominios a su computadora. Los dominios también están vinculados a otros objetos, como registros, problemas, etc.

<a href="https://help.glpi-project.org/glpi-12/management/domains.md" class="button secondary">Ir a Dominios</a>

***

## Aplicaciones

Las aplicaciones incluyen todas las aplicaciones de negocio gestionadas dentro de GLPI. Se pueden vincular a otro objeto de GLPI (computadora, aplicación, etc.) así como a otra aplicación.

<a href="https://help.glpi-project.org/glpi-12/management/appliance.md" class="button secondary">Ir a Aplicaciones</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambio de Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***

### Agrupación

Esta sección describe cómo agrupar software que tiene los mismos nombres en subentidades, lo que permite agrupar el software de las Entidades hijas en la entidad madre.

!!! info
    Esto solo está disponible para plataformas multientidad.

Cómo realizar una agrupación:

1. Si el software no existe en la entidad madre, cree en esta entidad madre un software cuyo nombre sea estrictamente idéntico al nombre del software en las Entidades hijas
2. Abra el formulario del software de la entidad madre
3. Active la recursividad (subentidades en Sí en la parte superior derecha); esto hará que aparezca una nueva pestaña `Grouping` después de la pestaña `History`
4. Abra esta pestaña; se muestra una lista con el software que tiene los mismos nombres en las Entidades hijas
5. Seleccione las líneas apropiadas y valide la agrupación

!!! warning
    Esta operación no se puede deshacer

Esta agrupación tiene los siguientes efectos:

*  Las licencias se adjuntan al software en la entidad principal, pero permanecen en las subentidades de origen
* Las versiones se fusionan, no más duplicados en la entidad principal
* El software antiguo se mueve a la papelera

!!! info
    Al utilizar una herramienta de inventario de terceros, algunos pasos adicionales son obligatorios:

    * Vaciar la papelera después de agrupar; de lo contrario, la sincronización restaurará el software antiguo en caso de una nueva versión
    * Asociar el mismo proveedor al nuevo software; como la sincronización verifica el nombre del proveedor, de lo contrario se crearía un nuevo software


---