> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/tabs/database_instances.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Instancias de base de datos

Una instancia de base de datos agrupa todas las bases de datos recuperadas del mismo servidor (por ejemplo, todas las bases de datos en una instancia de MySQL).

![Bdd instances - global view](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/1oVnVyWcIyv1uWsU3Tiy/bdd_instances_view.png)

!!! info
    Estas instancias se pueden agregar mediante el inventario automático o de forma manual.

!!! tip
    Tenga en cuenta que si modifica un campo manualmente, se considerará bloqueado. Esto evitará que se modifique la próxima vez que se cargue el inventario automático.

    Para obtener más información, consulte [bloqueo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/management/tabs/broken-reference/README.md)

En el formulario de una instancia de base de datos, está disponible la siguiente información:

![Bdd instances - details view](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Gqy0ZydQx9tdcgKioYlT/bdd_instances_details_view.png)

* Tipo de ítem: define el **tipo de ítem** en el cual está instalada la base de datos.
* Ítem: define el **ítem** en el cual está instalada la base de datos.
* Nombre
* [Estado](https://help.glpi-project.org/glpi-12/advanced-configuration/status.md)
* Asociable a un ticket: Sí / Nota
* [Location](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Database instance type](https://help.glpi-project.org/glpi-12/tabs/common_fields/asset_type.md) (MySQL, PostgreSQL, MariaDB, etc.)
* [Technician in charge](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Manufacturer](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [User](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* Versión
* [Comments](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* [Update source](https://help.glpi-project.org/glpi-12/tabs/common_fields/update_source.md)
* Activo: Sí / No
* Categoría de la instancia de base de datos
* Tiene respaldo: Sí/No
* Fecha del último respaldo:*date*
* Puerto
* Ruta

## Análisis de impacto

[Análisis de impacto](https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md) permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Esto se puede guardar y exportar.

## Bases de datos

[Bases de datos](https://help.glpi-project.org/glpi-12/management/databases.md) enumera todas las bases de datos presentes en la instancia.

## Gestión

[Gestión](https://help.glpi-project.org/glpi-12/tabs/management.md) de información financiera y administrativa; esta información es visible en la pestaña "Gestión" del formulario del elemento actual.

## Contratos

GLPI admite la gestión de [contratos](https://help.glpi-project.org/glpi-12/management/contract.md) para administrar tipos de contratos como préstamos, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y hacer un seguimiento de la renovación de contratos.

## Documentos

La pestaña de [documentos](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos al elemento actual (PDF, txt, png, etc.).

Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

## Base de conocimiento

Enumera todos los artículos de la [base de conocimiento](https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md) relacionados con el elemento actual.

## Tickets

Ver todos los [tickets](https://help.glpi-project.org/glpi-12/tabs/tickets-list.md) vinculados al elemento actual.

## Problemas

Esta pestaña se refiere a todos los [problemas](https://help.glpi-project.org/glpi-12/assistance/problems.md) relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

## Cambios

[Cambio](https://help.glpi-project.org/glpi-12/assistance/changes.md) muestra una lista de todos los cambios relacionados con el elemento actual. Desde esta pestaña no se puede vincular un cambio directamente, puede hacerlo desde **Asistencia** > **Cambios** > **Elementos**.

Puede crear un nuevo cambio desde esta página, el cual quedará vinculado al elemento actual que tenga seleccionado.

## Enlaces

Los [Enlaces](https://help.glpi-project.org/glpi-12/setup/external_links.md) ofrecen varias posibilidades. Enviar el archivo del objeto GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

## Certificados

Vincule un [certificado](https://help.glpi-project.org/glpi-12/management/certificates.md) a su registro. Puede administrar los certificados en **Gestión** > **Certificados**

## Bloqueos

Los [Bloqueos](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/management/tabs/broken-reference/README.md) se utilizan para evitar que un campo sea modificado cuando se carga el inventario. Puede bloquear o desbloquear los campos que desee en un elemento de GLPI.

## Notas

[Nota](broken://pages/XipgLcc0ZI9rHIHkMeM7) le permite agregar texto en formato enriquecido y adjuntar un documento.

## Dominios

Puede adjuntar [Dominios](https://help.glpi-project.org/glpi-12/management/domains.md) al elemento actual. Los dominios también están vinculados a otros elementos, como registros, problemas, etc.

## Aplicaciones

[Aplicaciones](https://help.glpi-project.org/glpi-12/management/appliance.md) incluye todas las aplicaciones de negocio administradas dentro de GLPI. Se pueden vincular a otro elemento de GLPI (computadora, aplicación, etc.) así como a otra aplicación.

## Historial

La pestaña *History* se utiliza para mostrar cualquier Cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del Cambio.
* Fecha y hora en que se realizó el Cambio.
* Usuario que realizó el Cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del Cambio que se realizó.

La descripción del Cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *All*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---