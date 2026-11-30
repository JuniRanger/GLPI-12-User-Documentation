[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/system.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
![System configuration](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/kSnhfniZCcKdT2M34DXd/system_general.png)Sistema

Esta pestaña le permite ver un resumen de la información sobre el servidor web, configurar la información del proxy y definir la información de registro que se debe registrar.

## Sistema


# 

[](Nivel de registrohttps://help.glpi-project.org/glpi-12/administration/logs.md Cada evento interno de la aplicación se registra en los registros, que son visibles en )Administración > Registros* ****.
`files/_log`* Registros en archivos (SQL, correo electrónico, acciones automáticas...)** : Es posible registrar ciertos eventos adicionales (SQL, notificaciones, acciones automáticas...) en archivos. Estos archivos están luego disponibles en ** directorio
* **Número máximo de acciones automáticas (realizadas mediante CLI)** Al configurar acciones automáticas, es posible determinar que se ejecutarán mediante un sistema externo a GLPI (CLI). Por defecto, estas acciones se ejecutan una por una. Es posible aumentar el número de ejecuciones que se inician simultáneamente.
[](Réplica SQLhttps://help.glpi-project.org/glpi-12/setup/general/sql_replicas.md Permite el uso de una o más bases de datos de réplica. Las réplicas pueden configurarse además en )Réplicas SQL* **** pulsar la tecla Tab después de habilitar esta opción.

`index.php?skipMaintenance=1`**

## Modo de mantenimiento

Se puede activar un modo de mantenimiento para permitir una operación técnica, como una actualización, por ejemplo. Un mensaje de mantenimiento es configurable y se mostraría en la página de inicio de sesión. En modo de mantenimiento, aún puede acceder a GLPI a través de *.

![Maintenance mode](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ujMWKFiE1nTYOCseESMw/maintenance_mode.png)

***

## Configuración del proxy

Si GLPI está detrás de un proxy, es necesario indicar la información para que GLPI pueda acceder a Internet. Esto afecta la verificación de nuevas versiones, la obtención de feeds RSS, etc.

![Proxy configuration](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/IBIXtzANZ6MAn5q54A2m/proxy_configuration.png)

***

## **Datos de telemetría**

Los datos de telemetría son datos que se envían para su análisis, como el rendimiento, el uso de complementos, etc. Esta opción se ofrece durante la instalación o actualización de GLPI. Se puede desactivar utilizando la acción automática. [](https://help.glpi-project.org/glpi-12/setup/crontasks.md#telemetry-telemetry ()ver acciones automáticas`telemetry`****)

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/jd3tGC4SnMUlYFTLGzRi/telemetry_data.png" alt=""><figcaption><p>Los datos de telemetría permiten</p></figcaption></figure>

!!! info
    Solo recopilamos los siguientes datos: el uso de los complementos, estadísticas sobre el rendimiento y la capacidad de respuesta de las características de la interfaz de usuario, la memoria y la configuración del hardware.

***

## **Actualización de GLPI**

Verifique si hay una nueva versión de GLPI disponible

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ErohFHNxYM5tQbDBT4VT/glpi_udpate.png" alt=""><figcaption><p>Verificar si hay una nueva versión disponible</p></figcaption></figure>

***

`Copy system information`## Información sobre la instalación y configuración del sistema**

La siguiente pantalla enumera toda la información necesaria de GLPI para informar a laequipo de desarrollo de GLPI sobre un fallo. Se recomienda hacer clic en ** botón que añadirá una versión de texto enriquecido de las tablas de información del sistema a tu portapapeles. Este formato se muestra de forma más limpia en GitHub que si lo copias directamente.

![Information about system](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/KoA5ZaJKqNh3SrLOCOek/information_system.png)

Puede ver los detalles de cada opción:

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lC7p6IWRjQhPst4mJ1Nd/information_system_detail.png" alt=""><figcaption><p>Sistemas de información detallados</p></figcaption></figure>


---