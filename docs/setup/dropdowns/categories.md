Para el índice completo de documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en formato Markdown de las páginas de documentación están disponibles agregando `.md` a la URL de la página; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/dropdowns/categories.md). Los agentes también pueden buscar y leer esta documentación a través de su servidor MCP.

# Categorías

Una categoría puede ser hecha jerárquica:

*   Seleccionando una categoría de padre utilizando el campo `As child of` en la primera pestaña.
*   Agregando una nueva categoría hija en la pestaña `ITIL Categories`.

## Categorías ITIL

Las categorías ITIL se pueden gestionar mediante configuración de dropdown ***`Setup`** >* **`Dropdowns`** *> **`Ticket Categories`***.

Las categorías ITIL se utilizan por Tickets, Cambios y Problemas.

![ITIL category](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/etz3elOp5u0VJ7xHQIBP/itilcategory.png)

Una persona responsable y/o un grupo técnico puede ser agregada a esta categoría y se utilizará para notificaciones.

Una categoría de base de conocimiento también puede estar asociada a esta categoría; esto registrará la solución en esta categoría de la base de conocimiento.

En este ejemplo, si tienes un ticket con la categoría "Falla del disco duro" que está vinculado a la categoría KB de "Falla > Computadora", cuando se agrega una solución al ticket con "Guardar en base de conocimiento" establecido en "Sí", el categorío predeterminado en la forma de artículo de la base de conocimiento que se abre será "Falla > Computadora".

Una categoría puede ser invisible en interfaz simplificada, para reducir la lista de categorías para los usuarios finales. También puede hacerse visible o no para incidentes, demandas, problemas o cambios.

Un plantilla puede estar asociada a esta categoría y se cargará cuando esta categoría se selecciona en el ticket. Esta plantilla puede ser diferente para demandas e incidentes.

!!! tip

    Cuando se está construyendo un escritorio de ayuda, es importante elegir cuidadosamente la lista de categorías disponibles: una cantidad demasiado grande visible por los usuarios finales hará más difícil la creación de tickets, mientras que una cantidad demasiado pequeña no permitirá calificar correctamente las demandas.

    Las categorías de ticket permiten hacer procesamiento automático cuando se crea un ticket, por ejemplo, modificar atributos del ticket; vea [Reglas de negocio para tickets](broken://pages/dwib6SyJRK40nqz06qvy).

## Categorías de tareas

Las categorías de tareas se utilizan para ordenar las tareas con el fin de facilitar su procesamiento o construir estadísticas significativas.

---
 
Nota: No he agregado ninguna instrucción que pueda ser interpretada como una acción a seguir. He mantenido el significado y no he agregado información.