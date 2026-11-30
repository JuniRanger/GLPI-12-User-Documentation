> Para consultar el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles añadiendo `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/statistics.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Estadísticas

El grupo de estadísticas incluye informes sobre tickets, así como informes provenientes de complementos.

Los informes se pueden parametrizar para un intervalo de tiempo determinado.

## Informes sobre tickets

### **Global**

Muestra estadísticas generales sobre los tickets:

* Número de tickets abiertos, resueltos, atrasados y cerrados;
* Tiempo promedio de procesamiento, resolución, cierre y duración real;
* Número de encuestas de satisfacción, abiertas o respondidas;
* Satisfacción promedio.

### **Por ticket:**

Muestra estadísticas sobre los elementos de los tickets, seleccionados mediante un menú desplegable (solicitante, técnico asignado, impacto...).

La tabla muestra los siguientes elementos en cuatro grupos:

* Número de tickets abiertos, resueltos, atrasados y cerrados;
* Número de encuestas de satisfacción abiertas, número de respuestas y satisfacción promedio;
* Tiempo promedio `Take into account` (duración entre la apertura del ticket y la primera acción en el mismo, seguimiento, tarea o solución), tiempo de resolución o tiempo de cierre;
* Duración real del ticket, promedio y total (duración real del tiempo asignado del técnico para las acciones pertinentes al ticket).

### **Por características de hardware**

Muestra estadísticas sobre los elementos de computadora definidos en los elementos asociados de un ticket (por ejemplo, modelo, sistema operativo, placa madre...)

La tabla agrupa los mismos números definidos en las estadísticas por tickets.

Para estos dos tipos de informes, el botón ![stats\_item](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/wd66pktiRTEVKcGfbkXH/stats_item.png) ubicado en cada línea de resultado permite mostrar las estadísticas en forma de gráfico.

### **Por hardware**

Muestra el número de tickets asignados a cada hardware, ordenados por número de tickets.

La opción **Ver gráficos**, cuando está disponible, permite mostrar el resultado como un gráfico circular.

!!! info
    Cuando las estadísticas se realizan sobre un elemento estructurado en árbol (grupos o categorías, por ejemplo), hay dos presentaciones disponibles:

    * Normal: se muestran todos los valores
    * Árbol: solo se muestran los valores del mismo nivel, teniendo en cuenta los tickets adjuntos a los elementos secundarios. Es posible navegar dentro del árbol de valores.


---