[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/security.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Seguridad

Esta pestaña contiene la configuración de seguridad relacionada con la política de contraseñas, la autenticación de dos factores y las sesiones activas.

***

## Política de seguridad de contraseñas

* Obligar a los usuarios a utilizar contraseñas que cumplan con la política de seguridad

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/bNO6YLtVEDJKWHcW6J4N/password_security_policy.png" alt=""><figcaption></figcaption></figure>

***

### Configuración de la política de seguridad

La política de seguridad solo se aplica si esta opción está habilitada.

* Longitud mínima de la contraseña
* Se requiere un dígito para la contraseña
* La contraseña debe contener al menos una letra minúscula.
* La contraseña debe contener al menos una letra mayúscula.
* Se requiere un símbolo para la contraseña

***

### Política de expiración de contraseñas

Las siguientes opciones pueden configurarse como parte de la política de seguridad de contraseñas:

* Retraso en la expiración de la contraseña (en días)
* Tiempo de notificación de vencimiento de la contraseña (en días)
* Retraso antes de la desactivación de la cuenta (en días)
* Periodo de validez del token de inicialización de la contraseña
* Impedir que los usuarios reutilicen contraseñas anteriores

***

## Autenticación de dos factores (2FA)

* 2FA Sufijo: Esto se añadirá en el nombre del emisor para la aplicación de autenticación.
* Implementar la autenticación de dos factores

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-8124023af41f914fd73adf3064f7fad722ee54a9%2Fsecurity-2fa.png?alt=media" alt=""><figcaption><p>Ver autenticación de dos factores</p></figcaption></figure>

***

## Sesiones

Esta pestaña muestra todas las sesiones de usuario activas y permite revocarlas. Información disponible:

* **Tipo**: tipo de conexión
* **Usuario**: muestra el nombre y apellido
* **Detalles**: versión del navegador, tipo de sistema operativo, etc.
* **Dirección IP**
* **Iniciar sesión**: hora de inicio de sesión del usuario
* **Última actividad**: hora de la última actividad detectada
* **Estado**: estado de la conexión
* **Acciones**: revocar una sesión

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-9ecce9b6d49a33fa4c09d571d31ac321a5594cb8%2Fsecutiry-sessions.png?alt=media" alt=""><figcaption><p>Detalles de las sesiones</p></figcaption></figure>

### Revocar una sesión

Revocar una sesión la cierra. El usuario deberá iniciar sesión nuevamente después de esta acción.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-73d76b1ce7d3f74a110093358325871e52eee6fe%2Fsecutiry-revok-session.png?alt=media" alt=""><figcaption><p>Revocar una sesión</p></figcaption></figure>

### Revocar todas las sesiones

También puede revocar todas las sesiones activas.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-99b288b187235609910fc2dda0f47049078325c4%2Fsecutiry-revok-all-sessions.png?alt=media" alt=""><figcaption><p>Revocar todas las sesiones activas</p></figcaption></figure>


---