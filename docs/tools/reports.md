[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tools/reports.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Informes

GLPI permite generar informes basados en los elementos gestionados:

* **Informe predeterminado**

  Este informe resume los equipos actuales, clasificados por tipo. Los ordenadores también están clasificados por sistemas operativos.
* **Según el contrato**

  Este informe muestra los equipos que están bajo un contrato de mantenimiento con un tercero y se pueden detallar por tipo de equipo y fecha de compra.

  Se permite la selección múltiple.

  Para agregar un tipo, es posible hacer clic en un área vacía y seleccionar un nuevo tipo. Lo mismo aplica para agregar una fecha.

  La tabla generada lista los elementos, ordenados por tipo, nombre, si están en la papelera, entidad, ubicación, fecha de compra y fecha de vencimiento del contrato, tipo de contrato y fechas de inicio y fin del contrato.
* **Por año**

  Igual que el informe según el contrato, pero también enumera los equipos sin contrato.
* **Información financiera y administrativa sobre el hardware**

  Este informe muestra un resumen de la información financiera para ordenadores, impresoras, equipos de red, pantallas, periféricos y teléfonos.

Es posible obtener un informe para un período determinado.

La tabla generada enumera, ordenadas por tipo de artículo, nombre, entidad, valor, valor contable neto, Coste Total de Propiedad (TCO), fecha de compra, fecha de inicio y fecha de vencimiento de la garantía. Se dispone de un resumen que muestra el valor total y el valor contable neto, tanto por tipo de artículo como para todos los artículos.
`Hardware financial and administrative information`* Otra información financiera y administrativa**

  Igual a **, pero no para cartuchos, licencias y consumibles.
* **Informe de red**

  Se pueden generar tres tipos de informes: por ubicación, por dispositivo o por conexión de red.
* **Préstamo**

  Este informe muestra un resumen de las reservas actuales, futuras y pasadas de un usuario específico.
{% hint style="info" %}* Estado**

  Este informe muestra un resumen de diferentes estados, ordenados por tipo de equipo.

**
El rango de informes posibles se puede ampliar añadiendo al GLPI el siguiente complemento: <https://plugins.glpi-project.org/#/plugin/reports>
{% endhint %}


---