> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/advanced-configuration/cache.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Uso del caché

## Uso del caché

La información sobre el uso del caché está disponible en **`Configuration`** > **`General`** > **`System`**.

Si uno de los sistemas de caché Redis (TLS o TCP) o Memcached está presente en el servidor, GLPI lo utilizará automáticamente. El sistema se basa en Symfony Cache.

El caché permite mejorar el rendimiento en ciertas operaciones relativamente pesadas, como la carga de traducciones o el cálculo de árboles de Entidades.

Hay dos cachés distintos en GLPI:

* El caché de la base de datos
* El caché de las traducciones

Esta distinción permite evitar almacenar el caché de traducción en una red, lo que podría generar demasiadas solicitudes en la red y, en última instancia, tener un impacto negativo.

Por el contrario, el caché de la base de datos debe estar en la red en caso de múltiples front-ends.

Para permitirle ajustar la configuración o utilizar otro sistema de caché, se propone una solución manual. Para aprovecharla, agregue a la tabla `glpi_configs` una clave `cache_db` y/o `cache_trans` para el contexto `core` y adapte el valor según lo que desee.

Para configurar el caché, consulte el comando:

```php
php bin/console cache:configure --help
```

Consulte el método `Config::getCache()` y la [documentación de Symfony Cache](https://symfony.com/doc/current/the-fast-track/fr/21-cache.html) para obtener más información.

!!! warning
    Si instala varias instancias de GLPI en el mismo servidor, el espacio de nombres del caché debe ser único por instancia.

    Si ha especificado su propio espacio de nombres en la configuración, ¡asegúrese de que sea único en cada instancia!

***

## OPCache

OPCache almacena en la memoria los archivos PHP precompilados, lo que mejora el rendimiento. Lo único que debe hacer es instalarlo en su instancia de PHP y configurarlo (la configuración predeterminada debería funcionar bien en la gran mayoría de los casos).

Sin embargo, en instancias que puedan tener un uso intensivo, puede ser útil no incluir los archivos de fuentes para PDFs en este caché. De hecho, ocupan mucho espacio y la ganancia es relativamente mínima.

Para excluir los archivos de fuentes del caché, todo lo que tiene que hacer es ingresar su ruta completa en un archivo de lista negra para opcache. La ruta a este archivo está determinada por la directiva de configuración `opcache.blacklist_filename` ( `/etc/php.d/opcache-glpi.blacklist` por ejemplo en Fedora). Si su instancia de GLPI está en la carpeta `/var/www/`, la ruta a excluir será `/var/www/html/glpi/glpi-12/vendor/tecnickcom/tcpdf/fonts/`.

Por supuesto, la ubicación del archivo de configuración y la ruta a las fuentes deben adaptarse según su sistema y su tipo de instalación.


---