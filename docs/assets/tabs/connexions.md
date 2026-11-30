> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/tabs/connexions.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Conexiones

Esta pestaña permite gestionar las conexiones directas entre un equipo y sus elementos conectados.

Las conexiones directas representan la relación entre diferentes hardwares vinculados física o virtualmente.

## Desde un equipo

La conexión se puede realizar hacia uno o varios elementos de tipo pantalla, impresora, periférico o teléfono. Para cada tipo de objeto conectado, se muestran su nombre, número de serie y número de inventario.

## Desde un elemento que no sea un equipo

Para agregar una conexión, seleccione el equipo en la lista desplegable que se presenta en la parte superior de la tabla.

En este caso, la conexión solo se puede realizar a un único equipo. La tabla enumerará el nombre de este equipo, así como sus números de serie y de inventario.

!!! info
    La eliminación de una conexión se puede realizar desde la entrada de cada hardware conectado (pestaña `Connections`) mediante acciones masivas.

!!! info
    Cada eliminación o adición de una conexión se registra en el historial del equipo.

!!! info
    Si se utiliza un inventario nativo o una herramienta de inventario de terceros, la información de las conexiones se puede importar y actualizar automáticamente.


---