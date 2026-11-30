> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/tabs/antivirus.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Antivirus

Esta pestaña, llamada `Antivirus` y visible en una entrada de `Computer`, permite administrar el antivirus que se ejecuta en una computadora.

Un antivirus se caracteriza por:

* Nombre
* Inventario automático
* Fabricante
* Versión de antivirus
* Versión de la base de datos de firmas
* Activo / no activo
* Actualizado
* Fecha de expiración

!!! info
    Cada eliminación o adición de un antivirus se registra en el historial de la computadora.

!!! info
    Si se utiliza un inventario nativo o una herramienta de inventario de terceros, la información del antivirus se puede importar y actualizar automáticamente.

## Agregar un antivirus

* Haga clic en **Agregar un antivirus**
* Ingrese la información del antivirus
* Si el [fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md) no existe, puede agregar uno

!!! info
    **la fecha de expiración** es únicamente para fines administrativos, para conocer la fecha de caducidad del antivirus.

## Eliminar un antivirus

Para eliminar un antivirus, solo necesita hacer clic en **Eliminar permanentemente**

!!! info
    Si el antivirus sigue presente en la estación de trabajo, se volverá a registrar durante el siguiente inventario automático. También tendrá que eliminarlo en la estación de trabajo en cuestión.


---