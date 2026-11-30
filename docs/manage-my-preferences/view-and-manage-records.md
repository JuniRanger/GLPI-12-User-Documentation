> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/manage-my-preferences/view-and-manage-records.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Ver y administrar registros

Mostrar todas las listas de registros y todos los detalles de un registro siempre funciona de la misma manera en GLPI. Ya sea una lista de computadoras, teléfonos o un ticket, la presentación sigue el mismo principio.

Una lista de elementos se puede obtener de 2 maneras:

* Desde el motor de búsqueda

  > Desde el motor de búsqueda, después de determinar los criterios y validar la búsqueda, se muestra una lista de registros. De forma predeterminada, ningún criterio de búsqueda limita la lista de registros propuestos, y la visualización se limita a los primeros `x` registros de la lista, lo cual es configurable en las preferencias.
* Desde otra lista

  > Algunas pestañas ofrecen una lista de elementos relacionados. Por ejemplo, desde una lista de computadoras, haga clic en el nombre de la computadora y luego navegue a la pestaña de software. Se muestra la lista de software instalado en esa computadora.

Los detalles de un registro se muestran en forma de pestañas que agrupan información similar. Para una computadora, la información financiera y la lista de software se encuentran en dos pestañas separadas.

## Personalizar visualización

Las columnas que se muestran en la lista de inventario completa se pueden configurar. Haga clic en el botón <i class="fa-wrench">:wrench:</i>. Es posible agregar, eliminar y reordenar las columnas mostradas.

* **Vista global**: se aplica a todos los perfiles con acceso a una parte del inventario: por lo tanto, modificar esta parte será visible para todos los usuarios.
* **Vista personal**: se aplica únicamente al usuario que ha iniciado sesión y anula la configuración de la vista global. Esta vista solo está disponible si tiene el permiso *Vista de usuario* relacionado con la *Visualización de resultados de búsqueda*.

    > Esta pestaña también permite restablecer la personalización de visualización para diferentes listas. El usuario puede, para cada tipo de objeto, revertir a la visualización predeterminada eliminando dicha personalización.


---