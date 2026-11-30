> Para consultar el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/tabs/locks.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Bloqueos

Los bloqueos evitan que cierta información sea modificada durante la retroalimentación automática del inventario. Estos bloqueos se activan cuando se ha realizado una modificación manual.

## Bloquear un campo

Para bloquear un campo, debe modificar los datos de este campo manualmente.

Cuando un campo se modifica manualmente, aparece un candado junto al título:

## Desbloquear un campo

* Para desbloquear un campo, vaya al objeto de GLPI en el que se encuentra el bloqueo
* En la pestaña de bloqueo, haga clic en la casilla de verificación del elemento para desbloquear
* Haga clic en **Acciones**
* Luego en **Eliminar permanentemente**
* Y en **Enviar**

El candado ya no está presente en el campo y ahora puede ser modificado por el inventario automático.

Todos los cambios se almacenarán en la pestaña **historial**.


---