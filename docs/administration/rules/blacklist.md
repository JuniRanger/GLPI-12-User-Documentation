> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/rules/blacklist.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Lista negra

**Las listas negras** se aplican principalmente durante la **importación automática de inventario** (a través de GLPI Agent) para ignorar ciertos dispositivos, direcciones IP o direcciones MAC no deseados (por ejemplo, interfaces VPN virtuales, bucles de retorno (loopbacks) y direcciones MAC genéricas).

Estas listas negras también se pueden encontrar en **`Setup`**> **`Dropdowns`** > **`Blacklists`**.

* IP
* MAC
* Número de serie
* UUID
* Correo electrónico
* Modelo
* Nombre
* Fabricante

En el campo **`value`**, es posible utilizar expresiones regulares como **`/^0+$/`**, **`/\d\.\d(\.\d)?/`**, etc.


---