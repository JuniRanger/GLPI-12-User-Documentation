> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/collectors.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Receptores

Se puede acceder a la configuración de receptores desde el menú `Configuration` > `Receivers`.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/K8ZnDrArn4Qi1wHiSiWl/receiver_view.png" alt=""><figcaption><p>Vista general del receptor</p></figcaption></figure>

Un receptor permite importar correos electrónicos desde un buzón y convertirlos en tickets de GLPI. Un [mecanismo de enrutamiento](#collectors_rules) los llevará a la entidad de destino.

Un receptor está asociado a una dirección de correo electrónico. Es posible agregar tantos receptores como desee. Por supuesto, cuantos más receptores configure, más tiempo tomará la importación.

***

## Configuración del servidor

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/R19x1srqxAD4krR1awJV/receiver_server_configuration.png" alt=""><figcaption><p>Configuración del servidor</p></figcaption></figure>

Para declarar un nuevo colector, deberá proporcionar un nombre de servidor, así como opciones de conexión (IMAP o POP, SSL, TLS, validación de certificado). Es posible limitar el tamaño máximo de los archivos adjuntos (sin importación, o de 1 a 100 Mio). Este valor de configuración se hereda de la configuración principal (`Setup` > `General` > `Assistance`). Una opción de configuración permite cambiar la fecha de creación de los tickets entre la fecha de importación o la fecha del correo electrónico.

!!! tip
    También es posible utilizar el protocolo [OAuth IMAP](https://help.glpi-project.org/doc-plugins/plugins-glpi/oauthimap.md) disponible en el marketplace para sincronizar sus colectores.

***

## Autenticación

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/x3dJev0BYVnPgIO8pZoK/receiver_authentification.png" alt=""><figcaption><p>Configuración de autenticación</p></figcaption></figure>

Ingrese el nombre de usuario y la contraseña de la cuenta de usuario del servicio IMAP. Si está utilizando OAuth IMAP, consulte el plugin OAuth IMAP.

<a href="https://help.glpi-project.org/doc-plugins/plugins-glpi/oauthimap.md" class="button secondary">Ir a OAuth IMAP</a>

***

## Configuración de carpetas

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/nX16ZU0qxyLQ4vpBi4fH/receiver_setup_folder.png" alt=""><figcaption><p>Configuración de carpetas</p></figcaption></figure>

Opcionalmente, puede definir las carpetas que se utilizarán para:

* Carpeta de correo entrante (bandeja de entrada predeterminada)
* Carpeta de archivo de correo aceptado
* Carpeta de archivo de correo rechazado

Haga clic en <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/aObdzP8ZMBG5TaJ8hs50/receiver_cta_folder.png" alt="" data-size="line">, ingrese la contraseña si se le solicita. Elija la carpeta para cada opción.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/xeMN1WAdDG9jtuOJahRA/receiver_folder.png" alt="" width="405"><figcaption><p>Ejemplo de una lista de archivos</p></figcaption></figure></div>

***

## Opciones de recopilación

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Gb3bkur2MXGmito5LCkN/receiver_setup_collect.png" alt=""><figcaption><p>Configuración de las opciones de recopilación</p></figcaption></figure>

Puede establecer opciones de recopilación como:

* **Tamaño máximo de cada archivo importado por el receptor de correos**: sin importaciones superiores a 99 MB
* **Usar Reply-To como solicitante (cuando esté disponible)**: Sí/No
* **Agregar usuarios en CC como observadores**: Sí/No
* **Crear automáticamente un usuario a partir del correo electrónico**: Sí / No
* **Usar la fecha del correo electrónico en lugar de la de recolección**: Sí / No
* **Agregar usuarios en TO como observador**: Sí / No
* **Recolectar solo correos no leídos**: Sí / No

***

## Validación del receptor

Una vez validado el formulario, puede probar la conexión y la recuperación de mensajes usando el botón dedicado.

Los receptores que tengan errores se indicarán encima de la lista. En ese caso, el número de errores sucesivos se mostrará en el formulario de configuración del colector.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/MynjsP0YJS4IEuU7XidP/receiver_error.png" alt=""><figcaption><p>Error del receptor</p></figcaption></figure>

***

## Acciones automáticas

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ahmyYq04D4vGx7PNCDV9/receiver_auto_actions.png" alt=""><figcaption><p>Descripción general de las acciones automáticas del colector</p></figcaption></figure>

Una [acción automática](https://help.glpi-project.org/glpi-12/setup/crontasks.md) realizará la importación en los receptores configurados; el tiempo entre dos ejecuciones se puede configurar en el formulario de tarea automatizada.

Otra acción automática enviará notificaciones cuando cualquier colector falle repetidamente al importar correos electrónicos. Consulte la [configuración de notificaciones](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/configuration/modules/configuration/notifications.md).

!!! warning
    Las respuestas a correos electrónicos generados desde GLPI para tickets se limpian al importarlas desde un colector: todo el contenido entre las etiquetas `up` y `bottom` se eliminará. Las respuestas deben realizarse antes o después del mensaje original.

***

## Listas negras

Los receptores pueden usar un mecanismo de lista negra para eliminar contenidos recurrentes pero inútiles, como las firmas de correo electrónico.

La lista negra también puede evitar que se importen correos electrónicos desde direcciones de correo electrónico específicas; esto puede ser útil para evitar el spam o para gestionar alias de correo electrónico.

***

## Reglas para asignar un ticket abierto a través de un receptor <a href="#collectors_rules" id="collectors_rules"></a>

GLPI implementa un mecanismo para enrutar los tickets abiertos por correo electrónico, con el fin de crearlos en la entidad correcta. Esto se basa en el motor de reglas.

!!! info
    si las notificaciones no están habilitadas en la configuración, el menú no aparece en **Reglas**.

Los criterios disponibles son:

* nombre del receptor
* solicitante
* dominio de correo electrónico, ya sea conocido o no
* encabezados de correo electrónico: `auto_submitted`, `from`, `in_reply_to`, `received`, `subject`, `to`, `X-Auto-Response-Suppress`, `X-priority`, `X-UCE-Status`
* cuerpo del correo electrónico.

Por último, existe un tercer tipo de criterios que opera sobre datos específicos del usuario o de la configuración de las entidades:

* **dominio de correo electrónico conocido**: verifica que el dominio de correo electrónico del correo enviado corresponda a un dominio ingresado en una entidad. Este criterio permite eliminar, por ejemplo, todo el spam, es decir, los mensajes que no provienen de dominios autorizados
* **usuario: grupo**: verifica que el usuario de GLPI asociado a la dirección de correo electrónico del remitente pertenezca a un grupo determinado;
* **usuario con el perfil**: el usuario tiene el perfil seleccionado. Si este perfil está asignado en varias entidades, el ticket se crea en **`Default entity`** del usuario (preferencias de usuario), siempre que este perfil esté permitido allí, incluso mediante recursividad. De lo contrario, no se encuentra ninguna entidad;
* **usuario con un único perfil**: el usuario tiene un solo perfil en GLPI. Si este perfil está asignado a varias entidades, no se encuentra ninguna entidad;
* **usuario que cuenta con un único perfil**: el usuario tiene el perfil seleccionado, asignado a una única entidad. Este criterio solo está disponible en el modo multientidad.

Las acciones son el rechazo del ticket (con o sin notificación del rechazo al emisor), o la importación en una entidad (manual, desde TAG, desde el dominio de correo, desde el perfil de usuario).

!!! warning
    La acción **`Entity based on user's profile`** debe combinarse con al menos un criterio de perfil: **`User featuring the profile`**, **`User with a single profile`** o **`User featuring a single profile`**. Este criterio le indica al motor qué perfil usar para encontrar la entidad del usuario.

    Sin un criterio de perfil, la regla coincide, pero no se determina ninguna entidad: todos los correos electrónicos coincidentes se rechazan con el motivo `Unable to affect the email to an entity`.

!!! tip
    **Por ejemplo**

    Para crear el ticket en la entidad del usuario, incluida una entidad hija:

    * Criterio: **`User featuring the profile`** **`is`** *`Self-Service`*;
    * Acción: **`Entity based on user's profile`** **`Assign`** **`Yes`**.

    Una acción **`Entity`** establecida en la entidad raíz funciona sin un criterio de perfil, pero crea cada ticket en esa entidad.

!!! warning
    El motor se detiene en la primera regla que coincida.

!!! info
    ejemplo

    Un ejemplo de uso del motor es el siguiente:

    1. regla que rechaza correos electrónicos cuyo dominio de correo electrónico es desconocido (sin tener en cuenta el spam);
    2. regla que rechaza mensajes de listas de correo;
    3. reglas que asignan correos electrónicos si el usuario tiene un solo perfil (caso de los usuarios de la interfaz simplificada);
    4. regla que asigna correos electrónicos a una entidad si el usuario tiene un perfil particular (p. ej., para superadministradores, que tienen acceso a todas las entidades, pero están físicamente en una entidad particular).


---