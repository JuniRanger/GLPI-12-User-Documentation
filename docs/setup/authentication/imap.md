> Para el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URLs de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/authentication/imap.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Autenticación desde IMAP

La interfaz de GLPI con servidores de correo como fuente de autenticación.

Esta fuente de autenticación se configura desde el menú `Setup > Authentication > Mail servers`.

Esta capacidad puede compensar la ausencia de un directorio o de un servidor CAS. Sin embargo, a diferencia de lo que es posible con otras fuentes de autenticación, no hay importación masiva disponible. Un usuario es autenticado por GLPI si el servidor de correo lo ha autenticado previamente.

La conexión al servidor de correo utiliza los protocolos IMAP o POP. Las opciones de cifrado SSL y TLS están disponibles. Se distingue entre el dominio de correo, que es la parte de la dirección de correo que sigue al carácter asterisco, y el nombre completamente calificado del servidor de correo, que puede servir varios dominios de correo.