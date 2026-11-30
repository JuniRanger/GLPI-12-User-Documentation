> Para consultar el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/tabs/volumes.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Volúmenes

Esta pestaña, llamada `Volumes` y visible en una entrada de `Computer`, permite administrar los volúmenes adjuntos a una computadora.

Un volumen adjunto a una computadora se caracteriza por:

* nombre
* partición física
* punto de montaje
* sistema de archivos
* tamaño total
* tamaño disponible
* algoritmo y tipo de cifrado

Es posible desde una entrada de `Computer` agregar un volumen haciendo clic en el botón `Add a volume`.

Es posible desde una entrada de `Computer` modificar un volumen existente haciendo clic en el enlace debajo de su nombre.

!!! info
    Cada eliminación o adición de un volumen se registra en el historial de la computadora.

!!! info
    Si se utiliza un inventario nativo o una herramienta de inventario de terceros, la información de los volúmenes se puede importar y actualizar automáticamente.


---