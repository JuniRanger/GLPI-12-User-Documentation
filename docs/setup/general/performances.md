[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/performances.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Rendimiento

Muestra información relacionada con los diferentes sistemas de almacenamiento en caché utilizados por GLPI, incluyendo:

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/D0pHor5b4Xijxt5lmIiP/performance.png" alt=""><figcaption></figcaption></figure>

* **Almacenamiento en caché de código PHP** - Mejora el rendimiento del motor PHP al interpretar los diferentes archivos PHP.
  * "Zend OPcache" está instalado.
  * Memoria
  * Tasa de éxito
  * Sin memoria
* **Almacenamiento en caché de datos de usuario** - Caché de uso general utilizado por GLPI:
  * Puede utilizar el comando "php bin/console cache:configure" para configurar el sistema de caché.
  * "sistema" de caché del sistema de archivos se utiliza
* **Almacenamiento en caché de traducción** - Caché utilizado para las traducciones, para evitar tener que leer los archivos de configuración para todas las traducciones.
{% hint style="info" %}"sistema" de caché de "filesystem" se utiliza

  * 
Los sistemas de caché para datos de usuario y traducciones se pueden modificar o configurar desde `cache:configure`{% endhint %}** Comando de línea de comandos.
**

***

### Modo de depuración

En modo de depuración, también tiene la capacidad de borrar los diferentes caches desde aquí.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/L2XvrFGO99d5LmolIXri/performance_debug_mode.png" alt=""><figcaption></figcaption></figure>


---