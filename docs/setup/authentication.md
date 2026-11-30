> Para el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URLs de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/authentication.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Autenticación

Aquí es donde GLPI gestiona la autenticación y la información de los usuarios.

GLPI utiliza su propia base de datos interna de usuarios. Estos usuarios se crean dentro de GLPI o se importan desde una o más fuentes externas. Según el tipo de fuente, la importación puede realizarse en masa o en el momento del inicio de sesión si el usuario aún no es conocido por GLPI pero existe en un servidor de autenticación externo con las credenciales correspondientes.

La configuración general de autenticación y la gestión de servidores de autenticación externos pueden realizarse en el menú Configuración > Autenticación.

La asignación de autorizaciones se describe en la documentación Reglas de asignación de autorizaciones de usuario.

!!! info
    El proceso de autenticación es el siguiente:

    1. Un usuario ingresa su nombre de usuario y contraseña en GLPI.
    2. GLPI verifica si el usuario ya está registrado en su base de datos y, si no lo está:
       1. GLPI prueba los métodos de autenticación configurados uno por uno (Interno > LDAP > IMAP > Otro).
       2. Cuando la autenticación tiene éxito, el usuario se crea en la base de datos de GLPI y el método de autenticación se almacena con él.
       3. Si ningún método de autenticación logra autenticar al usuario, se muestra un mensaje de error indicando que su nombre de usuario o contraseña es incorrecto.
    3. Si el usuario ya existía en la base de datos de GLPI o fue importado en el paso anterior:
       1. GLPI intenta autenticar al usuario utilizando únicamente la última fuente que lo autenticó correctamente.
       2. Si la autenticación falla, se muestra un mensaje de error indicando que su nombre de usuario o contraseña es incorrecto.
    4. Se inicia el motor de autorizaciones con la información del usuario:
       1. Si el motor ha concedido una o más autorizaciones al usuario, entonces este usuario tiene acceso a GLPI.
       2. Si al usuario no se le ha concedido ninguna autorización, entonces el usuario será conocido por GLPI pero no podrá iniciar sesión.

Para utilizar una fuente de autenticación externa, es posible que deba habilitar la extensión de PHP correspondiente.

Por ejemplo, las fuentes LDAP requerirán la extensión `php-ldap`.

No hay límite para el número de fuentes de autenticación que se pueden configurar.

Para permitir que GLPI cree automáticamente usuarios a partir de fuentes de autenticación externas al intentar iniciar sesión, esto debe estar habilitado en el formulario `Configuration` **>** `Authentication` **>** `Configuration`.

Al utilizar directorios LDAP, es posible configurar la acción que realiza GLPI cuando un usuario ya no está presente en el directorio LDAP desde este mismo formulario.

<table data-card-size="large" data-view="cards"><thead><tr><th align="center"></th><th data-hidden data-card-cover data-type="image">Imagen de portada</th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td align="center"><strong>CONFIGURACIÓN</strong></td><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/wXtr11zMEQBIb9tT3b37/setup.png">setup.png</a></td><td><a href="https://help.glpi-project.org/glpi-12/setup/authentication/configuration.md">Configurar autenticación externa</a></td></tr><tr><td align="center"><strong>LDAP</strong></td><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ZINtqjrQbBtAGz181ii1/LDAP.png">LDAP.png</a></td><td><a href="https://help.glpi-project.org/glpi-12/setup/authentication/ldap.md">Directorios LDAP</a></td></tr><tr><td align="center"><strong>IMAP</strong></td><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/oM49PUrgSGbDtlPxV1kz/IMAP.png">IMAP.png</a></td><td><a href="https://help.glpi-project.org/glpi-12/setup/authentication/imap.md">Autenticar desde IMAP</a></td></tr><tr><td align="center"><strong>OTROS</strong></td><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/0oNuNwDsbd8NBfBKbn6V/other.png">other.png</a></td><td><a href="https://help.glpi-project.org/glpi-12/setup/authentication/other.md">Otros métodos de autenticación externa</a></td></tr></tbody></table>


---