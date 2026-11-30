> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/overview/status.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Estado

La información de estado se utiliza frecuentemente para clasificar el hardware que se desecha, está disponible, asignado... Es posible crear nuevos valores de estado específicos para el sistema de información administrado por GLPI.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FT0Yl3lTzlTdvesA6IjyB%2Fstatus-asset-en.png?alt=media&amp;token=da9652bd-89aa-46a2-b8bd-e9f83bb77dce" alt=""><figcaption><p>Estados de los elementos</p></figcaption></figure>

La definición de nuevos estados y los tipos de objetos para los cuales se utilizarán es responsabilidad del administrador de GLPI y se pueden crear desde **`Setup`** > **`Dropdowns`** > **`Statuses of items`**. Estos estados definidos pueden ser recursivos para facilitar la gestión.

Cambiar el estado de un activo se puede hacer desde el formulario del activo o mediante acciones masivas.

***

## Reporte

Un [report](https://help.glpi-project.org/glpi-12/tools/reports.md) puede mostrar un resumen de los estados ordenados por tipos de Activos. La [global inventory search](https://help.glpi-project.org/glpi-12/assets/global.md) permite consultar elementos del inventario por estado.


---