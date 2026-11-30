> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible en [Markdown](https://help.glpi-project.org/glpi-12/glpi-command-line-interface-cli/available-commands.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Comandos disponibles

GLPI incluye una herramienta de CLI para ayudarle a administrar su instancia de GLPI. Esta interfaz es proporcionada por el script `bin/console`, el cual se puede ejecutar desde la raíz de su directorio de GLPI.

> Ejemplo: **`sudo -u`** [**`www-data`**](#user-content-fn-1)[^1] **`php bin/console system:status`**

Cada comando puede tener cero o más argumentos u opciones. Los argumentos son piezas de información posicionales, mientras que las opciones no lo son y llevan uno o dos guiones como prefijo.

!!! tip
    Para ver los comandos disponibles, puedes usar el comando **`php bin/console list`** o agregar **`--help`** al final de un comando para ver los argumentos disponibles.

***

## <i class="fa-computer">:computer:</i> Activos

### `assets:cleansoftware`

> Eliminar versiones de software desinstaladas y software sin versiones.

#### Opciones:

| Nombre  | Atajo | Descripción                              | Requerido | Predeterminado | Matriz | Negociable |
| ----- | -------- | ------------------------------------------ | -------- | ------- | ----- | ---------- |
| --max | -m       | Número máximo de elementos para procesar por ejecución | Sí       | 500     | No    | No         |

### `assets:purgesoftware`

> Purgar el software sin versiones que ha sido eliminado.

#### Opciones:

| Nombre | Atajo | Descripción                                | Requerido | Predeterminado | Matriz | Negociable |
| ---- | -------- | ------------------------------------------ | -------- | ------- | ----- | ---------- |
| -max | -m       | Número máximo de elementos a procesar por ejecución | Sí       | 500     | No    | No         |

### Desde la interfaz web de GLPI

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-d9fda23f9f4b4c618cbf44861541c4b6ceec8f42%2Fimage%20(16).png?alt=media" alt=""><figcaption></figcaption></figure>

***

## <i class="fa-building">:building:</i> Compilación

### `build:compile_scss`

> Compilar un archivo SCSS.

#### Opciones:

| Nombre      | Atajo | Descripción                                                         | Requerido | Predeterminado | Matriz | Negociable |
| --------- | -------- | ------------------------------------------------------------------- | -------- | ------- | ----- | ---------- |
| --file    | -f       | Archivo a compilar (compila todos los archivos SCSS de forma predeterminada)                | No       | \[]     | Sí    | Sí         |
| --dry-run |          | Simular la compilación sin guardar realmente los archivos CSS compilados | No       |         | No    | No         |

***

## <i class="fa-memory">:memory:</i> Caché

### `cache:clear`

> Borrar la caché de GLPI.

#### Opciones:

| Nombre      | Atajo | Descripción                                                                                          | Requerido | Predeterminado | Matriz | Negociable |
| --------- | -------- | ---------------------------------------------------------------------------------------------------- | -------- | ------- | ----- | ---------- |
| --context | -c       | Contexto de caché para limpiar (por ejemplo, 'core' o 'plugin:plugin\_name'). Todos los contextos se limpian de forma predeterminada. | Sí      | \[]     | Sí   | No         |

### `cache:configure`

> Establecer la configuración de la caché

#### Opciones:

| Nombre                   | Atajo | Descripción                                                                           | Requerido | Predeterminado | Matriz | Negociable |
| ------------------------ | -------- | ------------------------------------------------------------------------------------- | -------- | ----------- | ----- | ---------- |
| --context                |          | Contexto de caché (p. ej., 'core' o 'plugin:plugin\_name')                                 | Sí      | core    | No    | No         |
| --dsn                    |          | DSN del sistema de caché                                                                      | Sí      | \[]     | Sí   | No         |
| --use-default            |          | Desactiva la configuración de caché para usar la caché predeterminada del sistema de archivos para el contexto dado | No       |         | No    | No         |
| --skip-connection-checks |          | Omite las comprobaciones de conexión                                                               | No       |         | No    | No         |

!!! info
    **Ayuda**

    Sistemas de caché válidos:

    * Memcached
    * Redis (TCP)
    * Redis (TLS)

    Formato DSN de Memcached:

    * memcached://\[user:pass@]\[ip|host|socket\[:port]]\[?weight=int]

    Formato de DSN para Redis (TCP):

    * redis\://\[pass@]\[ip|host|socket\[:port]]\[/db-index]

    Formato de DSN para Redis (TLS):

    * rediss\://\[pass@]\[ip|host|socket\[:port]]\[/db-index]

    El espacio de nombres de la caché se puede utilizar para garantizar la separación o el almacenamiento compartido de datos de múltiples instancias de GLPI en el mismo sistema de caché.

### Uso

> * glpi:cache:configure --use-default
> * glpi:cache:configure --dsn=memcached://cache1.glpi-project.org --dsn=memcached://cache2.glpi-project.org
> * glpi:cache:configure --dsn=redis\://redis.glpi-project.org:6379/glpi

### `cache:debug`

> Depurar la caché de GLPI.

#### Opciones:

| Nombre    | Atajo | Descripción                                                     | Requerido | Predeterminado | Arreglo | Negociable |
| --------- | -------- | --------------------------------------------------------------- | -------- | ------- | ----- | ---------- |
| --key     | -k       | Clave de caché para depurar.                                        | Sí       | \[]     | Sí    | No         |
| --context | -c       | Contexto de caché a borrar (p. ej., 'core' o 'plugin:plugin\_name'). | Sí      | core    | No    | No         |

### `cache:set_namespace_prefix`

> Establecer el prefijo del espacio de nombres de la caché

#### Argumentos (en orden):

| Nombre | Descripción      | Requerido | Predeterminado |
| ------ | ---------------- | -------- | ------- |
| prefijo | Prefijo de espacio de nombres | Sí      |         |

***

## <i class="fa-command">:command:</i> Completado

### `completion`

> Muestra el script de autocompletado del shell

#### Instalación estática

{% stepper %}
{% step %}
Genera el script en un archivo de autocompletado global y reinicia tu shell:

**`bin/console completion nologin | sudo tee /etc/bash_completion.d/console`**

O guarda el script en un archivo local y ejecútalo:

**`bin/console completion nologin > completion.sh`**
{% endstep %}

{% step %}
Carga el archivo con source en cada uso del proyecto:

**`source completion.sh`**

O agregue esta línea al final de su archivo `~/.bashrc`:

**`source /path/to/completion.sh`**
{% endstep %}
{% endstepper %}

#### Instalación dinámica

* Agregue esto al final de su archivo de configuración del shell (por ejemplo, `~/.bashrc`):

**`eval "$(`**[**`/path/to/glpi`**](#user-content-fn-2)[^2]**`/bin/console completion nologin)"`**

***

## <i class="fa-gear">:gear:</i> Configuración

### `config:set`

> Establecer el valor de configuración

#### Argumentos (en orden):

| Nombre | Descripción                                                    ZXQ0006QXZ Requerido | Predeterminado |
| ----- | ---------------------------------------------------------------- | -------- | ------- |
| key   | Clave de configuración                                           | Sí     |         |
| valor | Valor de configuración (omita el argumento para ingresar el valor de forma interactiva) | Sí      |         |

#### Opciones:

| Nombre      | Atajo | Descripción           | Requerido | Predeterminado | Arreglo | Negociable |
| --------- | -------- | --------------------- | -------- | ------- | ----- | ---------- |
| --context | -c       | Contexto de configuración | Sí      | core    | No    | No         |

***

## <i class="fa-database">:database:</i> Base de datos

### `db:check_schema_integrity` ou `db:check`

> Verificar si hay diferencias de esquema entre la base de datos actual y el archivo de instalación.

#### Opciones

| Nombre                               | Atajo   | Descripción                                                                                   | Requerido | Predeterminado | Tabla | Negable |
| ------------------------------------ | -------- | --------------------------------------------------------------------------------------------- | -------- | ------- | ----- | --------- |
| --strict                             |          | Comparación estricta de definiciones                                                             | No       |         | No    | No        |
| --check-all-migrations               |          | Comprueba los tokens relacionados con todas las migraciones de bases de datos.                                              | No       |         | No    | No        |
| --check-innodb-migration             |          | Comprueba los tokens relacionados con la migración de "MyISAM" a "InnoDB".                                   | No       |         | No    | No        |
| --check-timestamps-migration         |          | Comprueba los tokens relacionados con la migración de "datetime" a "timestamp".                              | No       |         | No    | No        |
| --check-utf8mb4-migration            |          | Comprueba los tokens relacionados con la migración de "utf8" a "utf8mb4".                                    | No       |         | No    | No        |
| --check-dynamic-row-format-migration |          | Comprueba los tokens relacionados con la migración del formato de fila "DYNAMIC".                                   | No       |         | No    | No        |
| --check-unsigned-keys-migration      |          | Comprueba los tokens relacionados con la migración de enteros con signo a sin signo en claves primarias / foráneas. | No       |         | No    | No        |

### `db:configure`

> Configurar la base de datos

#### Opciones :

| Nombre                   | Atajo | Descripción                                                                      | Requerido | Predeterminado | Tabla | Negable |
| ---------------------- | -------- | -------------------------------------------------------------------------------- | -------- | --------- | ----- | --------- |
| --db-host              | -H       ZXQ0002QXZ Host de la base de datos                                                             | No       | localhost | No    | Sí        |
| --db-name              | -d       | Nombre de la base de datos                                                           | Sí       |           | No    | No        |
| --db-password          | -p       | Contraseña de la base de datos (se solicitará el valor si la opción se pasa sin valor) | No       |           | No    | Sí        |
| --db-port              | -P       | Puerto de base de datos                                                               | No       |           | No    | Sí      |
| --db-user              | -u       | Usuario de base de datos                                                              | Sí     |           | No    | No        |
| --reconfigure          | -r       | Reconfigurar la base de datos, sobrescribir el archivo de configuración si ya existe      | No       |           | No    | No        |
| --strict-configuration |          | Utilizar una configuración estricta para aplicar advertencias sobre usos obsoletos o desaconsejados | No       |           | No    | No        |

### `db:enable_timezones`

> Habilitar el uso de zona horaria.

### `db:install`

> Instalar esquema de base de datos

#### Opciones :

| Nombre                   | Atajo | Descripción                                                                                                                            | Requerido | Predeterminado | Tabla | Negable |
| ---------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------- | -------- | --------- | ----- | --------- |
| --db-host              | -H       | Host de la base de datos                                                                                                                 | No       | localhost | No    | Sí        |
| --db-name              | -d       | Nombre de la base de datos                                                                                                             | Sí     |           | No    | No        |
| --db-password          | -p       | Contraseña de la base de datos (se solicitará el valor si la opción se pasa sin valor)                                                           | No       |           | No    | Sí      |
| --db-port              | -P       | Puerto de la base de datos                                                                                                                          | No       |           | No    | Sí      |
| --db-user              | -u       | Usuario de la base de datos                                                                                                                          | Sí     |           | No    | No        |
| --reconfigure          | -r       | Reconfigura la base de datos, sobrescribe el archivo de configuración si ya existe                                                            | No       |           | No    | No        |
| --strict-configuration |          | Utiliza una configuración estricta para aplicar advertencias sobre usos obsoletos o no recomendados                                                       | No       |           | No    | No        |
| --default-language     | -L       | Idioma predeterminado de GLPI                                                                                                                  | No       | en\_GB    | No    | Sí        |
| --force                | -f       | Forzar la ejecución de la instalación, sobrescribiendo la base de datos existente                                             | No       |           | No    | No        |
| --enable-telemetry     |          | Permitir el envío de estadísticas de uso al servicio de telemetría ([https://telemetry.glpi-project.org](https://telemetry.glpi-project.org/))    | No       |           | No    | No        |
| --no-telemetry         |          | No permitir el envío de estadísticas de uso al servicio de telemetría ([https://telemetry.glpi-project.org](https://telemetry.glpi-project.org/)) | No       |           | No    | No        |

### `db:update`

> Actualizar el esquema de la base de datos a una nueva versión

#### Opciones

| Nombre             | Atajo | Descripción                                                                                                                            | Requerido | Predeterminado | Tabla | Negable |
| ------------------ | -------- | -------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------- | ----- | --------- |
| --allow-unstable   | -u       | Permitir actualización a una versión inestable                                                                                | No       |         | No    | No        |
| --force            | -f       | Forzar la ejecución de la actualización desde la versión v-1 de GLPI incluso si el esquema no ha cambiado                                                             | No       |         | No    | No        |
| --enable-telemetry |          | Permitir el envío de estadísticas de uso al servicio de telemetría ([https://telemetry.glpi-project.org](https://telemetry.glpi-project.org/))    | No       |         | No    | No        |
| --no-telemetry     |          | Prohibir el envío de estadísticas de uso al servicio de telemetría ([https://telemetry.glpi-project.org](https://telemetry.glpi-project.org/)) | No       |         | No    | No        |

***

## <i class="fa-stethoscope">:stethoscope:</i> Diagnóstico

### `diagnostic:check_documents_integrity`

> Verificar la integridad de los archivos para los documentos de GLPI.

### `diagnostic:check_html_encoding`

> Buscar contenido HTML mal codificado en la base de datos.

#### Opciones

| Nombre              | Atajo | Descripción                                                                      | Requerido | Predeterminado | Tabla | Negable |
| ----------------- | -------- | -------------------------------------------------------------------------------- | -------- | ------- | ----- | --------- |
| --fix \| --no-fix | -f       | Repara los problemas detectados                                                              | No       |         | No    | No        |
| --dump=DUMP       | -d       | Especifica la ruta del archivo donde se almacenarán las consultas SQL para deshacer los cambios. | No       |         | No    | No        |

### `diagnostic:check_source_code_integrity`

> Verifica la integridad de los archivos del código fuente de GLPI.

| Nombre             | Atajo | Descripción                                      | Requerido | Predeterminado | Tabla | Nillable |
| ---------------- | -------- | ------------------------------------------------ | -------- | ------- | ----- | -------- |
| --diff           | -d       | Muestra las diferencias entre los archivos modificados | No       |         | No    | No       |
| --allow-download |          | Permite descargar la versión de GLPI si es necesario | No       |         | No    | No       |

***

## <i class="fa-life-ring">:life-ring:</i> Ayuda

### `help`

> Muestra ayuda para cada comando

| Nombre            | Atajo | Descripción                                                                                                 | Requerido | Predeterminado | Tabla | Nillable |
| --------------- | -------- | ----------------------------------------------------------------------------------------------------------- | -------- | ------- | ----- | -------- |
| --format=FORMAT |          | Muestra el resultado de acuerdo con el formato de salida seleccionado (`txt`, `xml`, `json` o `md`. Predeterminado: `txt`) | No       |         | No    | No       |
| --raw           |          | Para mostrar la ayuda de comandos sin formato                                                                             | No       |         | No    | No       |

***

## <i class="fa-user-gear">:user-gear:</i> LDAP

### `ldap:sync`

> Sincronizar usuarios con la información del servidor LDAP

#### Opciones

<table><thead><tr><th>Nombre</th><th width="106">Atajo</th><th width="291">Descripción</th><th>Requerido</th><th>Predeterminado</th><th>Tabla</th><th>Permite nulos</th></tr></thead><tbody><tr><td>--only-create-new</td><td>-c</td><td>Crear solo usuarios nuevos</td><td>No</td><td></td><td>No</td><td>No</td></tr><tr><td>--only-update-existing</td><td>-u</td><td>Actualizar solo usuarios existentes</td><td>No</td><td></td><td>No</td><td>No</td></tr><tr><td>--ldap-server-id</td><td>-s</td><td>Sincronizar únicamente los usuarios vinculados a este servidor LDAP</td><td>No</td><td>[]</td><td>Sí</td><td>Sí</td></tr><tr><td>--ldap-filter</td><td>-f</td><td>Filtro para aplicar a la búsqueda LDAP</td><td>No</td><td></td><td>No</td><td>Sí</td></tr><tr><td>--begin-date</td><td></td><td>Fecha de inicio para aplicar en el filtro "modifyTimestamp" (consulte <a href="http://php.net/manual/en/datetime.formats.php">http://php.net/manual/en/datetime.formats.php</a> para conocer los formatos compatibles)</td><td>No</td><td></td><td>No</td><td>Sí</td></tr><tr><td>--end-date</td><td></td><td>Fecha de fin para aplicar en el filtro "modifyTimestamp" (consulte <a href="http://php.net/manual/en/datetime.formats.php">http://php.net/manual/en/datetime.formats.php</a> para conocer los formatos compatibles)</td><td>No</td><td></td><td>No</td><td>Sí</td></tr><tr><td>--deleted-user-strategy</td><td>-d</td><td><p>Estrategia forzada utilizada para usuarios eliminados (acciones configuradas predeterminadas: "0,0,0")<br>Se esperan tres valores separados por comas.</p><p>1) Acciones en la cuenta del usuario:</p><ul><li>0: No hacer nada</li><li>1: Deshabilitar</li><li>2: Mover a la papelera<br></li></ul><p>2) Acciones en los grupos asociados del usuario:</p><ul><li>0: No hacer nada</li><li>1: Eliminar grupos dinámicos</li><li>2: Eliminar todos los grupos<br></li></ul><p>3) Acciones en las autorizaciones del usuario:</p><ul><li>0: No hacer nada</li><li>1: Eliminar autorizaciones dinámicas</li><li>2: Eliminar todas las autorizaciones</li></ul></td><td>No</td><td></td><td>No</td><td>Sí</td></tr><tr><td>--restored-user-strategy</td><td>-r</td><td><p>Forzar la estrategia utilizada para los usuarios restaurados (acción actual configurada: "0"). Los valores posibles son:</p><ul><li>0: No hacer nada</li><li>1: Restaurar (quitar de la papelera)</li><li>3: Habilitar</li></ul></td><td>No</td><td></td><td>No</td><td>Sí</td></tr></tbody></table>

***

## <i class="fa-list">:list:</i> Lista

### `list`

> El comando list enumera todos los comandos

* También puede mostrar comandos para un namespace específico:

```bash
bin/console list database
```


* También puede exportar información en otros formatos utilizando la opción --format:

```bash
bin/console list --format=xml
```


* También es posible obtener la lista sin procesar de comandos (útil para integrar un ejecutor de comandos):

```bash
bin/console list --raw
```


## <i class="fa-gears">:gears:</i> Mantenimiento

### `maintenance:disable`

> Deshabilitar el modo de mantenimiento

### `maintenance:enable`

> Habilitar el modo de mantenimiento

#### Opciones

| Nombre | Atajo | Descripción | Requerido | Predeterminado | Tabla | Negación |
| ------ | -------- | ---------------------------------- | -------- | ------- | ----- | -------- |
| --text | -t       | Texto para mostrar durante el mantenimiento | No       |         | No    | Sí      |

***

## <i class="fa-shop">:shop:</i> Marketplace

### `marketplace:download`

> Descargar un complemento del marketplace de GLPI

#### Argumentos (en orden):

| Nombre  | Descripción | Requerido | Predeterminado |
| ------- | ----------- | -------- | ------- |
| plugins | Clave de plugin | Sí       | \[]     |

#### Opciones

| Nombre  | Atajo | Descripción                                             | Requerido | Predeterminado | Tabla | Negación |
| ------- | -------- | ------------------------------------------------------- | -------- | ------- | ----- | -------- |
| --force | -f       | Forzar la descarga aunque el complemento ya esté descargado | No       |         | No    | No       |

### `marketplace:info`

> Obtener información sobre un plugin

#### Argumentos (en orden):

| Nombre | Descripción | Requerido | Predeterminado |
| ------ | ----------- | -------- | ------- |
| plugin | Clave del plugin | Sí | |

### `marketplace:search`

> Buscar en el mercado (marketplace) de GLPI

#### Argumentos (en orden)

| Nombre | Descripción | Requerido | Predeterminado |
| ---- | ----------- | -------- | ------- |
| term | Término de búsqueda | No       |         |

### `marketplace:upgrade`

> Descargue todos los complementos a sus últimas versiones compatibles, actualice todos los complementos activos y reactive aquellos que estaban activos.

#### Opciones

| Nombre              | Atajo | Descripción                                                                                              | Requerido | Predeterminado | Tabla | Negación |
| ------------------- | -------- | -------------------------------------------------------------------------------------------------------- | -------- | ------- | ----- | -------- |
| --username=USERNAME | -u       | Nombre de usuario utilizado durante el script de instalación (entre otras cosas para definir los derechos de administración de complementos) | No       |         | No    | No       |

***

## <i class="fa-left-right">:left-right:</i> Migración

### `migration:appliances_plugin_to_core`

> Migrar datos desde el plugin Appliances a las tablas principales de GLPI

#### Opciones

| Nombre          | Atajo | Descripción                          | Requerido | Predeterminado | Tabla | Negación |
| ------------- | -------- | ------------------------------------ | -------- | ------- | ----- | -------- |
| --skip-errors | -s       | No salir en caso de errores de importación | No       |         | No    | Ninguno  |

### `migration:databases_plugin_to_core`

> Migrar datos del complemento Bases de datos a las tablas principales de GLPI

#### Opciones

| Nombre        | Atajo | Descripción                          | Requerido | Predeterminado | Tabla | Negación |
| ------------- | -------- | ------------------------------------ | -------- | ------- | ----- | -------- |
| --skip-errors | -s       | No salir en caso de errores de importación | No       |         | No    | Non      |

### `migration:domains_plugin_to_core`

> Migrar datos del plugin Domains a las tablas principales de GLPI

#### Opciones

| Nombre          | Atajo | Descripción                  | Requerido | Predeterminado | Tabla | Negación |
| ------------- | -------- | ---------------------------- | -------- | ------- | ----- | -------- |
| --skip-errors | -s       | No salir en errores de importación | No       |         | No    | No       |

### `migration:dynamic_row_format`

> Convertir las tablas de la base de datos al formato de fila "Dynamic" (requerido para soporte del conjunto de caracteres "utf8mb4").

### `migration:formcreator_plugin_to_core`

> Migrar datos del complemento Formcreator a las tablas principales de GLPI

| Nombre              | Atajo | Descripción                                                                 | Requerido | Predeterminado | Tabla | Negación |
| ----------------- | -------- | --------------------------------------------------------------------------- | -------- | ------- | ----- | -------- |
| --dry-run         |          | Simular la migración                                                      | No       |         | No    | No       |
| --form-id=FORM-ID |          | Importar únicamente formularios específicos con los IDs proporcionados (se permiten múltiples valores). |          |         |       |          |

### `genericobject_plugin_to_core`

> Migrar datos del plugin de objetos genéricos a las tablas principales de GLPI

| Nombre      | Atajo | Descripción            | Requerido | Predeterminado | Tabla | Negación |
| --------- | -------- | ---------------------- | -------- | ------- | ----- | -------- |
| --dry-run |          | Simular la migración | No       |         | No    | No       |

### `migration:migrate_all`

> Ejecutar todas las migraciones opcionales recomendadas.

### `migration:myisam_to_innodb`

> Migrar tablas MyISAM a InnoDB

### `migration:racks_plugin_to_core`

> Migrar datos del complemento Racks a las tablas principales de GLPI

#### Opciones

| Nombre                  | Atajo | Descripción                                                                                                                 | Requerido | Predeterminado | Tabla | Negación |
| ----------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------- | -------- | ------- | ----- | -------- |
| --ignore-other-elements | -i       | Ignorar modelos y elementos "PluginRacksOther"                                                                               | No       |         | No    | No       |
| --skip-errors           | -s       | No salir por errores de importación                                                                                            | No       |         | No    | No       |
| --truncate              | -t       | Eliminar los datos principales existentes                                                                                   | No       |         | No    | No       |
| --update-plugin         | -u       | Ejecutar la actualización del complemento Racks (debe tener los archivos para la versión 1.8.0 para realizar esta operación) | No       |         | No    | No       |
| --without-plugin        | -w       | Habilitar migración sin archivos de plugin (no podemos garantizar que los datos del plugin sean compatibles con la versión soportada 1.8.0) | No       |         | No    | No       |

### `migration:timestamps`

> Convertir los campos "datetime" a "timestamp" para usar zonas horarias.

### `migration:timestamps`

> Migrar las claves primarias y foráneas a enteros sin signo

### `migration:utf8mb4`

> Convertir el juego de caracteres de la base de datos de "utf8" a "utf8mb4".

***

## <i class="fa-puzzle">:puzzle:</i> Plugins

### `plugin:activate`

> Activar uno o más plugins

#### Argumentos (en orden) :

| Nombre      | Descripción      | Requerido | Predeterminado |
| --------- | ---------------- | -------- | ------- |
| directory | Directorio del plugin | No       | \[]     |

#### Opciones

| Nombre | Atajo | Descripción | Requerido | Predeterminado | Tabla | Negación |
| ----- | -------- | ------------------------------ | -------- | ------- | ----- | -------- |
| --all | -a | Ejecutar el comando en todos los complementos | No | | No | No |

### `plugin:deactivate`

> Desactivar uno o más plugin(s)

#### Argumentos (en orden)

| Nombre      | Descripción      | Requerido | Predeterminado |
| --------- | ---------------- | -------- | ------- |
| directory | Directorio del plugin | No       | \[]     |

#### Opciones

| Nombre | Atajo | Descripción | Requerido | Predeterminado | Tabla | Negable |
| ----- | -------- | ------------------------------ | -------- | ------- | ----- | ------- |
| --all | -a | Ejecutar el comando en todos los complementos | No | | No | No |

### `plugin:install`

> Ejecutar el o los scripts de instalación del plugin

#### Argumentos (en orden)

| Nombre    | Descripción      | Requerido | Predeterminado |
| --------- | ---------------- | -------- | -------------- |
| directory | Directorio de plugin | No       | \[]          |

#### Opciones

| Nombre       | Atajo | Descripción                                                                                                                                                                                                    ZXQ0003QXZ Requerido ZXQ0004QXZ Predeterminado ZXQ0005QXZ Tabla ZXQ0006QXZ Negable ZXQ0007QXZ
| ---------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------- | ----- | ------- |
| --all      | -a       | Ejecutar el comando en todos los complementos                                                                                                                                                                | No       |         | No    | No      |
| --param    | -p       | <p>Parámetros adicionales para pasar a la función del gancho de instalación del plugin<br><br>- "-p foo" establecerá el valor del parámetro "foo" en verdadero<br>- "-p foo=bar" establecerá el valor del parámetro "foo" en "bar"</p> | No       | \[]     | Sí    | Sí      |
| --username | -u       | Nombre de usuario utilizado durante el script de instalación (entre otras cosas, para definir los derechos de administrador del plugin)                                                                                                       | Sí       |         | No    | No      |
| --force    | -f       | Forzar la ejecución de la instalación, incluso si el plugin ya está instalado                                                                                                                                          | No       |         | No    | No      |

### Uso

> glpi:plugin:install -p foo=bar -p force myplugin

### `plugin:list`

> Listar los plugins instalados (desde el marketplace o instalados manualmente), habilitados, deshabilitados y aquellos que necesitan actualizaciones.

#### Opciones

| Nombre            | Atajo | Descripción                                     | Requerido | Predeterminado | Tabla | Negable |
| --------------- | -------- | ----------------------------------------------- | -------- | ------- | ----- | ------- |
| --format=FORMAT | -f       | Formato de salida (table o json), table por defecto | No       |         | Sí    | No      |
| --path          | -p       | Incluir la ruta a los plugins                     |          |         | Sí    |         |

### `plugin:resume_execution`

> Reanudar la ejecución de todos los plugins activos

### `plugin:suspend_execution`

> Suspender la ejecución de todos los plugins activos

### `plugin:uninstall`

> Ejecutar el script de desinstalación del plugin

#### Argumentos (en orden)

| Nombre      | Descripción      | Requerido | Predeterminado |
| --------- | ---------------- | -------- | ------- |
| directorio | Directorio de plugins | No       | \[]     |

***

## <i class="fa-ruler">:ruler:</i> Reglas

### `rules:process_software_category_rules`

> Procesar reglas de categoría de software

#### Opciones

| Nombre  | Atajo | Descripción                                                                        | Requerido | Predeterminado | Tabla | Negociable |
| ----- | -------- | ---------------------------------------------------------------------------------- | -------- | ------- | ----- | --------- |
| --all | -a       | Procesa la regla para todo el software, incluso aquellos que ya tienen una categoría definida | No       |         | No    | No        |

### `rules:replay_dictionary_rules`

> Volver a aplicar las reglas de diccionario en los elementos existentes

#### Opciones

<table><thead><tr><th>Nombre</th><th>Atajo</th><th width="296">Descripción</th><th>Requerido</th><th>Tabla</th><th>Negable</th></tr></thead><tbody><tr><td>--dictionary</td><td>-d</td><td><p>Diccionario a utilizar. Los valores posibles son:</p><ul><li>CableType</li><li>ComputerModel</li><li>ComputerType</li><li>DatabaseInstanceType</li><li>GlpiSocketModel</li><li>ImageFormat</li><li>ImageResolution</li><li>Manufacturer, MonitorModel</li><li>MonitorType</li><li>NetworkEquipmentModel</li><li>NetworkEquipmentType</li><li>OperatingSystem</li><li>OperatingSystemArchitecture</li><li>OperatingSystemEdition</li><li>OperatingSystemKernel</li><li>OperatingSystemKernelVersion</li><li>OperatingSystemServicePack</li><li>OperatingSystemVersion</li><li>PeripheralModel</li><li>PeripheralType</li><li>PhoneModel, PhoneType</li><li>Printer</li><li>PrinterModel</li><li>PrinterType</li><li>Software</li></ul></td><td>Sí</td><td>No</td><td>No</td></tr><tr><td>--manufacturer-id</td><td>-m</td><td>Si la opción está configurada, solo se procesarán los elementos con el ID de fabricante proporcionado. Actualmente solo está disponible para el diccionario Software.</td><td>Sí</td><td>No</td><td>No</td></tr></tbody></table>

***

## <i class="fa-shield-keyhole">:shield-keyhole:</i> Seguridad

### `security:change_key`

> Cambiar la clave de almacenamiento de contraseñas y actualizar los valores en la base de datos.

### `security:change_oauth_key`

> (Re)generar claves OAuth

<table><thead><tr><th>Nombre</th><th>Atajo</th><th width="189">Descripción</th><th>Requerido</th><th>Tabla</th><th>Negable</th></tr></thead><tbody><tr><td>--force</td><td>-f</td><td>Forzar la regeneración de las claves OAuth incluso si ya existen.</td><td>No</td><td>No</td><td>No</td></tr></tbody></table>


### `security:disable_2fa`

> Desactivar 2FA para todos los usuarios

#### Argumento

| Nombre | Descripción                       | Requerido | Predeterminado |
| ----- | --------------------------------- | -------- | ------- |
| login | Desactivar 2FA para uno o más usuarios | No       | \[]        |

### `security:session:list`

> Listar sesiones activas

#### Opciones

<table><thead><tr><th width="157">Nombre</th><th>Atajo</th><th>Descripción</th><th>Requerido</th></tr></thead><tbody><tr><td>--login=LOGIN</td><td>-u</td><td>Nombre de usuario</td><td>No</td></tr></tbody></table>


### `security:session:revoke`

> Revocar sesiones de inicio de sesión

<table><thead><tr><th width="157">Nombre</th><th>Atajo</th><th>Descripción</th><th>Requerido</th></tr></thead><tbody><tr><td>--login=LOGIN</td><td>-u</td><td>Nombre de usuario</td><td>No</td></tr><tr><td>--all</td><td>-a</td><td>Revocar todas las sesiones</td><td>No</td></tr><tr><td>--session-id=SESSION-ID</td><td>-s</td><td>ID de sesión a revocar</td><td>No</td></tr></tbody></table>

***

## <i class="fa-gears">:gears:</i> Sistema

### `system:check_requirements`

> Verificar los requisitos del sistema

### `system:list_services`

> Listar los servicios del sistema

### `system:status`

> Verificar el estado del sistema

#### Opciones

<table><thead><tr><th>Nombre</th><th>Atajo</th><th width="237">Descripción</th><th width="111">Requerido</th><th>Predeterminado</th><th>Tabla</th><th>Negable</th></tr></thead><tbody><tr><td>--private</td><td>-p</td><td>Anuncia información de estado. La información de estado privada puede contener datos potencialmente sensibles, como información de versiones.</td><td>No</td><td></td><td>No</td><td>No</td></tr><tr><td>--service</td><td>-s</td><td>El servicio a comprobar o all</td><td>No</td><td>all</td><td>No</td><td>Sí</td></tr></tbody></table>

***

## <i class="fa-clipboard-clock">:clipboard-clock:</i> Tarea

### `task:unlock`

> Desbloquear tareas automáticas

#### Opciones

<table><thead><tr><th>Nombre</th><th width="106">Atajo</th><th width="241">Descripción</th><th>Requerido</th><th>Tabla</th><th>Negable</th></tr></thead><tbody><tr><td>--all</td><td>-a</td><td>Desbloquear todas las tareas</td><td>No</td><td>No</td><td>No</td></tr><tr><td>--cycle</td><td>-c</td><td>Tiempo de ejecución (en ciclos) a partir del cual la tarea se considera bloqueada (retraso = frecuencia de la tarea * ciclo)</td><td>No</td><td>No</td><td>Sí</td></tr><tr><td>--delay</td><td>-d</td><td>Tiempo de ejecución (en segundos) a partir del cual la tarea se considera bloqueada (predeterminado: 1800)</td><td>No</td><td>No</td><td>Sí</td></tr><tr><td>--task</td><td>-t</td><td>Tipo de elemento::nombre de la tarea a desbloquear (p. ej., "MailCollector::mailgate")</td><td>No</td><td>Sí</td><td>Sí</td></tr></tbody></table>

***

## <i class="fa-screwdriver-wrench">:screwdriver-wrench:</i> Herramientas

### `tools:check_database_keys`

> Revisar la base de datos en busca de claves faltantes y erróneas

#### Opciones :

<table><thead><tr><th>Nombre</th><th width="216">Descripción</th><th>Requerido</th><th>Matriz</th><th>Negable</th></tr></thead><tbody><tr><td>--detect-misnamed-keys</td><td>Detectar claves mal nombradas</td><td>No</td><td>No</td><td>No</td></tr><tr><td>--detect-useless-keys</td><td>Detectar claves mal nombradas</td><td>No</td><td>No</td><td>No</td></tr></tbody></table>


### `tools:check_database_schema_consistency`

> Verificar la consistencia del esquema de la base de datos

### `tools:check_twig_templates_syntax`

> DESCRIPCIÓN A REALIZAR

### `tools:sdelete_orphan_logs`

> Eliminar registros (logs) huérfanos

#### Options

| Nombre      | Atajo | Descripción                                             | Requerido | Predeterminado | Matriz | Negable |
| --------- | -------- | ------------------------------------------------------- | -------- | ------- | ----- | --------- |
| --dry-run |          | Simula el comando sin eliminar realmente nada | No       |         | No    | No        |

### `tools:generate_api_snapshot`

> Actualiza una instantánea utilizada para las pruebas de versión de la API

#### Argumento

<table><thead><tr><th width="113">Nombre</th><th width="310">Descripción</th><th>Requerido</th><th>Predeterminado</th></tr></thead><tbody><tr><td>version</td><td>Versión de la API para actualizar la instantánea de</td><td>No</td><td>[]</td></tr></tbody></table>


### `tools:generate_dev_ldap`

> Crear un objeto AuthLDAP listo para usar

### `tools:generate_forms_for_each_illustrations`

> Generar un formulario por cada ilustración disponible

### `tools:generate_hooks_documentation`

> Generar la documentación de los ganchos (hooks) del plugin

### `tools:generate_illustration_translations`

> DESCRIPCIÓN POR HACER

### `tools:licence_headers_check`

> Verificar el encabezado de licencia en los archivos de código fuente

#### Opciones

<table><thead><tr><th width="157">Nombre</th><th>Atajo</th><th>Descripción</th><th>Requerido</th></tr></thead><tbody><tr><td>--plugin=PLUGIN</td><td>-p</td><td>Nombre del plugin</td><td>No</td></tr><tr><td>--directory[=DIRECTORY]</td><td>-d</td><td>Directorio a analizar (opcional)</td><td>No</td></tr><tr><td>--header-file[=HEADER-FILE]</td><td>​</td><td>Archivo de encabezado a usar (opcional)</td><td>No</td></tr><tr><td>--fix</td><td>-f</td><td>Corregir encabezados faltantes y desactualizados</td><td>No</td></tr><tr><td>--discard-extra-tags</td><td>​</td><td>Descartar etiquetas adicionales encontradas en los encabezados</td><td>No</td></tr></tbody></table>


### `tools:locales:compile`

> Compilar archivos MO a partir de archivos PO

#### Opciones

<table><thead><tr><th width="157">Nombre</th><th>Atajo</th><th>Descripción</th><th>Obligatorio</th><th>Predeterminado</th></tr></thead><tbody><tr><td>--plugin=PLUGIN</td><td>-p</td><td>Nombre del plugin</td><td>No</td><td>​</td></tr><tr><td>--directory=DIRECTORY</td><td>-d</td><td>Directorio para analizar (opcional)</td><td>No</td><td>​</td></tr></tbody></table>


### `tools:locales:extract`

> Extraer cadenas del proyecto para generar el archivo POT

### `tools:plugin:release`

> Construir un archivo comprimido de lanzamiento del plugin de GLPI

#### Opciones

<table><thead><tr><th width="157">Nombre</th><th>Atajo</th><th>Descripción</th><th>Requerido</th></tr></thead><tbody><tr><td>--plugin=PLUGIN</td><td>-p</td><td>Nombre del plugin</td><td>No</td></tr></tbody></table>


## <i class="fa-user-gear">:user-gear:</i> Usuario

### `user:create`

> Crear un nuevo usuario de GLPI en la base de datos interna

#### Argumento

| Nombre   | Descripción                          | Requerido | Predeterminado |
| -------- | ------------------------------------ | -------- | -------------- |
| username | Especifica el nombre del nuevo usuario | sí       | \[]        |

#### Opciones

<table><thead><tr><th>Nombre</th><th width="105">Atajo</th><th width="220">Descripción</th><th>Requerido</th><th>Tabla</th><th>Negable</th></tr></thead><tbody><tr><td>--password[=PASSWORD]</td><td>-p</td><td>Especificar la contraseña</td><td>No</td><td>No</td><td>No</td></tr><tr><td>--env=ENV</td><td></td><td>Entorno a utilizar. Los valores posibles son: <code>production</code>, <code>staging</code>, <code>testing</code>, <code>e2e_testing</code>, <code>development</code></td><td>No</td><td>No</td><td>Sí</td></tr><tr><td>--config-dir[=CONFIG-DIR]</td><td></td><td>Directorio de configuración a utilizar (esta opción es obsoleta)</td><td>No</td><td>No</td><td>Sí</td></tr></tbody></table>


### `user:delete`

> Eliminar un usuario

#### Argumento

| Nombre     | Descripción                                | Requerido | Predeterminado |
| -------- | ------------------------------------------ | -------- | ------- |
| username | Especifique el nombre de usuario a eliminar | Sí       | \[]     |

#### Opción

<table><thead><tr><th>Nombre</th><th width="255">Descripción</th><th>Requerido</th><th>Tabla</th><th>Negable</th></tr></thead><tbody><tr><td>--env=ENV</td><td>Entorno a utilizar. Los valores posibles son: <code>production</code>, <code>staging</code>, <code>testing</code>, <code>e2e_testing</code>, <code>development</code></td><td>No</td><td>No</td><td>Sí</td></tr><tr><td>--config-dir[=CONFIG-DIR]</td><td>Directorio de configuración a utilizar (esta opción es obsoleta)</td><td>No</td><td>No</td><td>Sí</td></tr></tbody></table>


### `user:disable`

> Desactivar un usuario

#### Argumento

| Nombre   | Descripción                                 | Requerido | Predeterminado |
| -------- | ------------------------------------------- | -------- | -------------- |
| username | Especifique el nombre de usuario a desactivar | Sí       | \[]          |

#### Opción

<table><thead><tr><th>Nombre</th><th width="257">Descripción</th><th>Requerido</th><th>Matriz</th><th>Negable</th></tr></thead><tbody><tr><td>--env=ENV</td><td>Entorno a utilizar. Los valores posibles son: <code>production</code>, <code>staging</code>, <code>testing</code>, <code>e2e_testing</code>, <code>development</code></td><td>No</td><td>No</td><td>Sí</td></tr><tr><td>--config-dir[=CONFIG-DIR]</td><td>Directorio de configuración a utilizar (esta opción está obsoleta)</td><td>No</td><td>No</td><td>Sí</td></tr></tbody></table>


### `user:enable`

> Habilitar un usuario

#### Argumento

| Nombre     | Descripción                                    | Requerido | Predeterminado |
| -------- | ---------------------------------------------- | -------- | -------------- |
| username | Indica el identificador del usuario a habilitar | Sí       | \[]            |

#### Opciones

<table><thead><tr><th>Nombre</th><th width="214">Descripción</th><th>Requerido</th><th>Matriz</th><th>Negable</th></tr></thead><tbody><tr><td>--env=ENV</td><td>Entorno a utilizar. Los valores posibles son: <code>production</code>, <code>staging</code>, <code>testing</code>, <code>e2e_testing</code>, <code>development</code></td><td>No</td><td>No</td><td>Sí</td></tr><tr><td>--config-dir[=CONFIG-DIR]</td><td>Directorio de configuración a utilizar (esta opción está obsoleta)</td><td>No</td><td>No</td><td>Sí</td></tr></tbody></table>


### `user:grant`

> Asignar un perfil a un usuario

#### Argumento

| Nombre   | Descripción                                                           | Requerido | Predeterminado |
| -------- | --------------------------------------------------------------------- | -------- | -------------- |
| username | Indica el identificador del usuario cuyo perfil debe ser modificado | Sí       | \[]            |

#### Opciones

<table><thead><tr><th>Nombre</th><th width="106">Atajo</th><th width="202">Descripción</th><th>Requerido</th><th>Matriz</th><th>Se puede negar</th></tr></thead><tbody><tr><td>--profile= PROFILE</td><td>-p</td><td>Perfil deseado</td><td>Sí</td><td></td><td></td></tr><tr><td>--entity=ENTITY</td><td>-e</td><td>Entidad [predeterminado: 0]</td><td>No</td><td></td><td></td></tr><tr><td>--recursive</td><td>-r</td><td>Recursividad del perfil en subentidades</td><td>No</td><td></td><td></td></tr><tr><td>--env=ENV</td><td></td><td>Entorno a utilizar. Los valores posibles son: <code>production</code>, <code>staging</code>, <code>testing</code>, <code>e2e_testing</code>, <code>development</code></td><td>No</td><td>No</td><td>Sí</td></tr><tr><td>--config-dir[=CONFIG-DIR]</td><td></td><td>Directorio de configuración a utilizar (esta opción está obsoleta)</td><td>No</td><td>No</td><td>Sí</td></tr></tbody></table>


### `user:reset_password`

> Restablecer la contraseña de un usuario en la base de datos interna

#### Argumento

| Nombre     | Descripción                                                         | Requerido |
| -------- | ------------------------------------------------------------------- | -------- |
| username | Indica el identificador del usuario cuya contraseña debe restablecerse | Sí       |

#### Opciones

<table><thead><tr><th>Nombre</th><th>Atajo</th><th width="228">Descripción</th><th>Requerido</th><th>Matriz</th><th>Se puede negar</th></tr></thead><tbody><tr><td>--password[=PASSWORD]</td><td>-p</td><td>Especificar la contraseña</td><td>No</td><td></td><td></td></tr><tr><td>--env=ENV</td><td></td><td>Entorno a utilizar. Los valores posibles son: <code>production</code>, <code>staging</code>, <code>testing</code>, <code>e2e_testing</code>, <code>development</code></td><td>No</td><td>No</td><td>Sí</td></tr><tr><td>--config-dir[=CONFIG-DIR]</td><td></td><td>Directorio de configuración a utilizar (esta opción está obsoleta)</td><td>No</td><td>No</td><td>Sí</td></tr></tbody></table>

***

[^1]: Para ser reemplazado por el usuario autorizado para usar los servicios web

[^2]: Para ser modificado con la ruta a su instancia de GLPI


---