> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/tabs/components.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Componentes

Esta pestaña, llamada `Components` y visible en una entrada de `Computer`, permite administrar los componentes de hardware de una computadora.

!!! info
    La adición o administración de componentes se encuentra en el menú [Configuración > Componentes](https://help.glpi-project.org/glpi-12/setup/components.md).

!!! info
    Si se utilizan varios componentes del mismo tipo, se agruparán en la vista.

Es posible agregar un componente seleccionando primero su familia en la lista desplegable en la parte superior de la tabla y luego su nombre y la cantidad de componentes a agregar.

Desde la vista de una computadora, es posible modificar un componente haciendo clic en el enlace debajo de su nombre.

Para actuar sobre varios componentes (por ejemplo, modificar un elemento del componente, activar información contable o modificarlos, eliminar un componente...), seleccione primero los componentes y luego use el botón `Actions` presente en la parte superior o inferior de la lista.

Si se seleccionan varios tipos de componentes diferentes, que no tienen las mismas características, para su modificación, en las acciones se preguntará en qué componente se debe aplicar la modificación.

El botón de selección en la columna izquierda permite seleccionar todos los componentes a la vez.

La selección a la derecha de la columna de tipo (línea gris) permite seleccionar todos los componentes del mismo tipo (procesador, memoria, interfaz de red...).

!!! info
    Es posible modificar las características de un componente únicamente para una computadora.

    > Desde la pestaña *Elements* del componente, haga clic en el enlace **Update**.
    >
    > A continuación, se muestran varias pestañas:
    >
    > * Pestaña "Elemento - Nombre del enlace del componente": enumera las características de este componente
    > * [Pestaña "Gestión"](https://help.glpi-project.org/glpi-12/setup/general/management.md) : administrar información administrativa y contable
    > * [Pestaña "Documentos"](https://help.glpi-project.org/glpi-12/management/documents.md) : documentos adjuntos
    > * [Pestaña "Historial"](https://help.glpi-project.org/glpi-12/tabs/historical.md) : historial de modificaciones
    > * [Pestaña "Contrato"](https://help.glpi-project.org/glpi-12/tabs/contracts.md) : gestión de contratos
    > * [Pestaña "Depuración"](https://help.glpi-project.org/glpi-12/tabs/debug.md) : solo si está conectado en modo de depuración
    > * [Pestaña "Todo"](https://help.glpi-project.org/glpi-12/tabs/all.md) : toda la información se muestra en una sola página
    >   {% endhint %}

!!! info
    Cada eliminación o adición de un componente se registra en el historial del equipo.

!!! info
    Si se utiliza el inventario nativo o una herramienta de inventario de terceros, la información de los componentes se puede importar y actualizar automáticamente.