Para el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en formato Markdown de las páginas de documentación están disponibles agregando `.md` a los URLs de página; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/dropdowns/index.md). Los agentes también pueden buscar y leer esta documentación a través del servidor MCP.

# Dropdowns

Algunas listas desplegables pueden ser configuradas en GLPI, incluyendo pero no limitándose a:

*   Locaciones
*   Estado de los items
*   Categorías de tickets
*   Nombres de software
*   Fabricantes

Algunos de estos dropdowns tienen valores por defecto agregados durante la instalación de GLPI cuando pueden beneficiar a muchos usuarios. Por ejemplo, GLPI define múltiples formatos de archivo del sistema por defecto.

La lista de tipos de listas desplegables puede variar dependiendo del perfil actual del usuario.

Las opciones de las listas desplegables pueden traducirse a múltiples idiomas, sin embargo esta función está desactivada por defecto. Puede habilitarse en `Setup > General > General setup`, lo que agregará una nueva pestaña en la forma de lista desplegable para gestionar las traducciones.

Algunas listas desplegables son simples y planas, mientras que otras pueden organizarse en una estructura de árbol definiendo su opción de padre.

Todas las opciones de las listas desplegables pueden tener un comentario que mostrará en otros formularios de GLPI al pasar el cursor sobre el ** icono de ayuda ** junto a la lista desplegable.

Los tipos de listas desplegables asociados con entidades mostrarán una "pila" icono (Igual que el ítem de menú de Entidad).

* [general](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/configuration/dropdowns/general/README.md)
* [asistencia](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/configuration/dropdowns/assistance/README.md)
* [calendario](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/configuration/dropdowns/calendar/README.md)
* [internet](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/configuration/dropdowns/internet/README.md)
* [otros](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/configuration/dropdowns/others/README.md)