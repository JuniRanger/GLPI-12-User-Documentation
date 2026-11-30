> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles añadiendo `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/logs.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Logs

Desde la versión GLPI 11, se introdujo una nueva página que permite **leer archivos de registro** directamente desde la interfaz web. Esta nueva característica simplifica el trabajo de los administradores y técnicos, ya que ya no es necesario conectarse al servidor ni abrir los archivos en un editor externo para ver su contenido.

En esta página, GLPI muestra una lista de todos los registros disponibles. Para cada registro, puede ver **su nombre, tamaño y fecha de la última modificación**. Esto le permite identificar rápidamente qué archivos son recientes o grandes.

!!! info

    * El nivel de registro se puede parametrizar en el campo **Log Level** de la pestaña **System** de la configuración general.
    * El período de retención de los registros se puede parametrizar en las acciones automáticas.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/qfp3cmQ5o0k9Q9LI4yMS/logs_global_view.png" alt=""><figcaption><p>Ver registros globales</p></figcaption></figure></div>

Hacer clic en un registro abre su contenido en la interfaz. La visualización se ha modificado para facilitar la lectura de los diversos datos. Los usuarios ahora pueden explorar fácilmente las líneas de registro sin salir de GLPI.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/AWv6DLWddwKgSdz8FVnl/view_details_logs.png" alt=""><figcaption><p>Ver detalles de los registros</p></figcaption></figure>

Esta página no se limita a archivos técnicos como `cron.log`, `mail-error.log` o `access-errors.log`. También proporciona acceso a los registros de eventos internos de GLPI.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/HBctQLh1lAMtG12wj1nv/events_logs.png" alt=""><figcaption><p>Ver otros registros</p></figcaption></figure></div>

Estos eventos corresponden a acciones realizadas en la aplicación: *creación de ticket, modificaciones de objetos, eliminaciones o incluso operaciones realizadas por un usuario*. Es una herramienta muy útil para auditar la actividad y comprender quién hizo qué en la herramienta.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/akf1htKHF7TTfIaSBMiF/tickets_logs.png" alt=""><figcaption><p>Registros de tickets</p></figcaption></figure>

Gracias a esta nueva función, ver los registros ahora es más fácil, rápido y visual. Los administradores ahorran tiempo al diagnosticar problemas (como errores de envío de correos electrónicos), monitorear la seguridad (como verificar intentos fallidos de acceso) o comprobar acciones realizadas en GLPI.

!!! warning
    Para acceder a esta página, debes tener el permiso **`System Logs` > `Read`** en la pestaña **Administration** de un **Perfil**.


---