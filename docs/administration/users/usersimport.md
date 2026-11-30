> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/users/usersimport.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Importar usuarios

Desde la lista de usuarios, hay tres opciones disponibles para agregar un usuario:

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-3e8a376fe3d0bb81917136a6b14d048a9df4f6ad%2Fadd-users-en.png?alt=media" alt=""><figcaption></figcaption></figure></div>

> * **Agregar usuario**: Abre un formulario de creación de usuario, similar al botón `Add`; requiere que al perfil se le otorgue autorización de creación de usuarios
> * **...Desde una fuente externa**: Importar usuarios desde una fuente externa
> * **Enlace de directorio LDAP**: Importar y sincronizar usuarios desde el directorio LDAP

***

## Importar usuarios desde una fuente externa

Este botón está disponible cuando al Perfil se le otorga la autorización *Adición externa* de usuario. Conocido el identificador de un usuario, GLPI permite buscar al usuario y su información de autenticación desde una fuente externa. Una vez completado el identificador de conexión del usuario, este identificador se busca en los directorios disponibles (botón *Importar desde directorios*) o en otras fuentes (botón *Importar desde otras fuentes*).

!!! warning

    * si se identifica a más de un usuario con el identificador proporcionado, no se realiza la adición
    * al usar un directorio de correo para la autenticación, no hay una lista de importación de usuarios disponible

La información personal del usuario se puede importar bajo ciertas condiciones desde un directorio LDAP; los usuarios importados desde un servidor de correo no obtienen información personal.

***

## Importar y sincronizar usuarios desde el directorio LDAP

Este botón está disponible cuando al Perfil se le otorga la autorización *Adición externa* de usuario. GLPI permite a los usuarios realizar búsquedas avanzadas en un directorio LDAP.

<a href="https://help.glpi-project.org/glpi-12/setup/authentication/ldap.md" class="button secondary">Ir a Configuración LDAP</a>

La interfaz está restringida a la lista de Entidad para las cuales el usuario conectado de GLPI tiene autorización (consulte [Administer user profiles](https://help.glpi-project.org/glpi-12/administration/profiles/profiles.md)).

Una vez que se selecciona una Entidad (si GLPI está en modo de múltiples entidades o si el usuario conectado tiene autorización para varias entidades), se muestra una lista de criterios basada en la información personal recopilada del directorio. La sintaxis de búsqueda para los campos es similar a la sintaxis del motor de búsqueda de GLPI (consulte [Search](https://help.glpi-project.org/glpi-12/search/search.md)). La búsqueda se puede limitar a los usuarios agregados o modificados en el directorio durante un intervalo de tiempo determinado siguiendo el enlace *Activate date filtering*.

!!! info

    * Para poder utilizar la interfaz simplificada, primero se deben haber configurado los parámetros LDAP para la Entidad utilizando *Administration > Entity* para asignar un directorio a la Entidad o se debe haber definido un directorio predeterminado.
    * Esta opción, junto con la búsqueda por criterios, permite omitir el límite de registros devueltos por el directorio para una solicitud LDAP (consulte [Authenticate users with LDAP directories](https://help.glpi-project.org/glpi-12/setup/authentication/ldap.md))
    * La interfaz simplificada no requiere autorización de escritura para los usuarios. Por lo tanto, un administrador de Activos o un técnico puede importar usuarios desde el directorio sin tener acceso a estos usuarios importados después de la importación. Esta opción es útil, por ejemplo, para un centro de llamadas o para un directorio del cual no se desea una importación masiva de usuarios.

### Modo simple

El modo simple le permite buscar una Entidad específica y agregar un criterio de búsqueda basado en inicio de sesión, correo electrónico, etc., y fechas de modificación.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-02ef235d00fa6365924559e6e720bafeef7d96d4%2Fimport-user-ldap-simplified.png?alt=media" alt=""><figcaption><p>Search simple mode</p></figcaption></figure>

### Modo experto

También se propone un **Expert Mode** siguiendo el enlace a la derecha del encabezado de la tabla. Este modo está disponible para los usuarios que cuentan con autorización de actualización, ya sea para la configuración general o para las Entidad.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f5211cc19306c2972dc33df1f29ace1ab5334b83%2Fimport-user-ldap-expert-en.png?alt=media" alt=""><figcaption><p>Modo experto de búsqueda</p></figcaption></figure>

A diferencia de la interfaz simple, los resultados no se filtran por Entidad: los únicos criterios disponibles son el directorio, la base y el filtro de búsqueda de usuarios.

!!! warning
    la interfaz avanzada está reservada para administradores que tengan conocimientos tanto del directorio LDAP como de la gestión de usuarios de GLPI.

Una vez importado desde un directorio, GLPI almacena el identificador único LDAP del usuario (el `distinguedName` o `DN`) además del identificador de conexión. Esto permite gestionar la actualización del identificador de conexión cuando el DN no se modifica. Por ejemplo, si el identificador de conexión es una dirección de correo electrónico, GLPI podrá actualizarlo sin recrear un nuevo usuario en caso de un cambio.

Si se configura una fuente de autenticación externa, es posible importar y sincronizar usuarios utilizando dicha fuente. Para el mantenimiento regular de la base de usuarios, se recomienda utilizar el comando de la CLI de GLPI `glpi:ldap:synchronize_users`. Para la gestión diaria, está disponible el mecanismo de importación manual (consulte arriba).


---