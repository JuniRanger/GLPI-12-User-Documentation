[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tabs/common_fields/alert_threshold.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
{% hint style="info" %}Umbral de alerta

El umbral de alerta es el valor mínimo en el que se activa una alerta. Puede establecer este campo entre "nunca" y 100.

Un umbral de reposición que representa la cantidad que desea tener en stock después de realizar un pedido.

Por ejemplo, desea tener 10 unidades de un determinado cartucho en stock, pero no vale la pena pedirlas hasta que tenga 2 o menos en stock (debido a descuentos por volumen, costos de procesamiento, etc.). Puede establecer su umbral de alerta en 2 y su valor de reposición en 10. Cuando reciba la notificación de alerta, le indicará cuál es el valor de reposición y le dirá claramente cuántas unidades debe ordenar para alcanzar ese valor (configurable en las plantillas de notificación).


# 
Para que las alertas sean efectivas, las notificaciones deben estar activadas; consulte [gestión de notificaciones](#configure_notifications).
{% endhint %}

Para que un cartucho sea instalable en una impresora, debe declararse como compatible con esta impresora.

La gestión del inventario compartido es posible definiendo el elemento como recursivo en una entidad. Entonces, los elementos estarán disponibles para todas las sub-entidades.