[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tabs/common_fields/stock_target.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Objetivo de stock

Esta opción le permite definir un umbral de gestión de inventario:

Esto le permite especificar la cantidad mínima ideal que desea mantener en su inventario. Si el stock real cae por debajo de este umbral, esto puede generar notificaciones, según su configuración.

Los administradores pueden supervisar fácilmente si el stock cae por debajo del objetivo y planificar las compras en consecuencia.

Ejemplo: Cuando se crea o configura una cartucho en GLPI, puede establecer este valor mínimo, por ejemplo, 10. GLPI entonces compara el stock actual con el stock objetivo. Si el stock actual es inferior al stock objetivo, GLPI genera una alerta.