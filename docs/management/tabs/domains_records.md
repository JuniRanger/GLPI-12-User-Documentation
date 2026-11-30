> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/tabs/domains_records.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Registros de dominios

## Registros de dominios

![List of attached records](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8L8JXXS7xmt7vqwBuu0T/domains-records.png)

## Las diferentes pestañas

### Análisis de impacto

[Análisis de impacto](https://help.glpi-project.org/glpi-12/setup/general/impact_analysis.md) permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Esto se puede guardar y exportar.

### Registros

Un objeto de tipo Registro almacena todos los tipos de registro que se pueden encontrar en una zona DNS o archivo de configuración de DNS: TXT, A, PTR, SDA, CNAME...

Este objeto debe estar asociado a un objeto de tipo Dominio.

Puede agregar un registro existente (en el campo Vincular un registro) o crear uno nuevo.

* Para agregar un nuevo registro, haga clic en **+Agregar**
* Ingrese los diferentes campos
  * Nombre
  * Tipo de registro
  * Técnico a cargo
  * Grupo a cargo
  * Fecha de creación
  * TTL
  * Datos
* Haz clic en **+Agregar**

!!! info
    Los tipos de registro no se limitan a los predeterminados y se pueden personalizar mediante la gestión de menús desplegables.

### Tickets

Ver todos los [tickets](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/management/tabs/broken-reference/README.md) vinculados a la computadora

### Problemas

Esta pestaña se refiere a todos los [problemas](https://help.glpi-project.org/glpi-12/assistance/problems.md) relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

### Documentos

La pestaña de [documentos](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

### Enlaces

Los [enlaces](https://help.glpi-project.org/glpi-12/setup/external_links.md) ofrecen varias posibilidades. Enviar el archivo del objeto GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

### Nota

La pestaña de [Notas](broken://pages/XipgLcc0ZI9rHIHkMeM7) proporciona un campo de texto libre para almacenar información adicional. Las notas se muestran en el orden de su creación. También puede agregar un documento

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todos*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---