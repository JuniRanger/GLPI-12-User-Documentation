[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tabs/common_fields/uuid.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
![UUI](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/YmrRcB2T3HwCBwyTuxos/UUID.png)UUID

`UUID (Universally Unique IDentifier)`

El 
# \` se actualiza automáticamente por el inventario automático. Este UUID es el identificador único de la placa base. Puede agregar/modificar esta información manualmente. Por defecto, si agrega o modifica este campo, se bloqueará y el inventario automático no modificará esta información. Puede desbloquear el campo.

Puede obtener este valor utilizando:

`dmidecode`Linux: `wmic path win32_computersystemproduct get uuid`
*  Windows: *
* MAC: **Logotipo de Apple > Acerca de este MAC > Informe del sistema > UUID de hardware**


---