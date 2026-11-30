[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/notifications/email_notifications.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Configuración de notificaciones por correo electrónico

Para que GLPI pueda enviar notificaciones por correo electrónico, se deberá configurar una conexión con un servidor de correo electrónico.

La configuración del servidor de correo electrónico se puede configurar de forma global, y luego se pueden modificar algunas opciones a nivel de entidad.

Las opciones de configuración global se pueden acceder desde la opción "Configuración de notificaciones por correo electrónico" en **Configuración > Notificaciones** página.

## Configuración global

La configuración global le permite establecer las siguientes opciones:

| **Opción**                                                                  | **Significado**                                                                                                                                                                      |
| --------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
`Administrator email` <p>                                                       <br> </p>Correo electrónico del administrador de GLPI.|Esto se puede utilizar como destinatario especial en las notificaciones.|                                                                                     |
`Administrator name` |                                                        | El nombre de visualización que se debe utilizar para la dirección de correo electrónico del Administrador.                                                                                                                     |
`From email` |                                                                | La dirección de correo electrónico que se debe utilizar en el campo "De" para los correos electrónicos enviados por GLPI.                                                                                                              |
`From name` <p>                                                                 <br> </p>El nombre de visualización que se utilizará para la dirección de correo electrónico de "De".|Este nombre será visible para los usuarios finales.|                                                                               |
`Reply-to address` |                                                          | La dirección de correo electrónico que se debe utilizar cuando el usuario responda a las notificaciones por correo electrónico.                                                                                                           |
`Reply-to name` |                                                             | El nombre de visualización para la dirección de correo electrónico de "Responder a".                                                                                                                          |
`No-Reply address` |                                                          | La dirección de correo electrónico para los correos electrónicos a los que no se debe responder.                                                                                                              |
`No-Reply name` |                                                             | El nombre de visualización que se utilizará para la dirección de correo electrónico "No-Reply".                                                                                                                          |
<p> <code></code>Añadir documentos a<br><code></code>notificaciones de tickets</p><p> <br> <br>Si está habilitado, los documentos adjuntos a un ticket se agregarán.</p>para enviarlas como enlaces.|Los enlaces utilizarán la URL de GLPI especificada en la configuración general.| |
`Email signature` |                                                           | Texto añadido al final de cada notificación.                                                                                                                                     |
`Way of sending emails` |                                                     | Método para enviar correos electrónicos (PHP, SMTP, SMTP+SSL, SMTP+TLS).                                                                                                                           |
`Max delivery retries` |                                                      | Número de veces que GLPI intentará enviar una notificación.                                                                                                                               |
`Try to deliver again in (minutes)` |                                         | Tiempo entre los intentos de entrega de la notificación.                                                                                                                                     |

Puede probar el envío de notificaciones utilizando el formulario de configuración global de notificaciones, intentando enviar un correo electrónico a la dirección de correo electrónico del Administrador especificada.

***

## Método de correo electrónico

### PHP

Esta opción no se puede configurar dentro de GLPI y debe realizarse en su configuración de PHP. Esta opción utiliza el `mail()` función de PHP.

!!! info
    El método de correo electrónico de PHP está bloqueado por la mayoría de los proveedores de alojamiento.

`SMTP`**

### SMTP

Las siguientes opciones de configuración están disponibles para * métodos de correo electrónico:

* **Verificar certificado:** Verifique que el servidor de correo electrónico tenga un certificado válido.
* **Servidor SMTP:** La dirección del servidor SMTP.
* **Puerto:** El puerto para comunicarse con el servidor SMTP.
  * Normalmente, este es el puerto 25. (o 587/465 para conexiones SSL o TLS). Consulte la documentación de su proveedor para obtener más información.
    Además, puede ser necesario realizar una configuración adicional si su proveedor lo requiere. [IMAP OAuth](https://help.glpi-project.org/doc-plugins/fr/plugins-glpi/oauthimap.md).
* **Inicio de sesión SMTP** (opcional): Nombre de usuario para autenticarse con el servidor de correo electrónico.
* **Contraseña de SMTP** (opcional): Contraseña para autenticarse con el servidor de correo electrónico.
* **Remitente del correo electrónico:** Esto podría ser necesario para algunos proveedores de correo electrónico. Debe coincidir con la dirección de correo electrónico del remitente (ver la tabla anterior).
  * Si no se especifica, se utilizará la dirección de correo electrónico del Administrador.

***

<a href="#smtp--oauth" id="smtp--oauth">SMTP + OAuth </a>### 

Es posible utilizar el protocolo OAuth junto con SMTP para enviar sus notificaciones. Los proveedores compatibles son:

<a href="https://help.glpi-project.org/tutorials/notifications/oauth_smtp_google" class="button secondary" data-icon="google"></a>Google* 
<a href="https://help.glpi-project.org/tutorials/notifications/oauth_smtp_entra" class="button secondary" data-icon="windows"></a>Entrar* 

***

## Configuración de la entidad

Las siguientes opciones se pueden modificar a nivel de entidad (consulte la configuración global para obtener más información sobre cada opción):

* Correo electrónico del administrador
* Nombre del administrador
* Dirección de respuesta
* Nombre de remitente
* Firma de correo electrónico

Las opciones a nivel de entidad pueden accederse para `Prefix for notifications`Notificaciones** campo en el formulario de la entidad.

Las siguientes opciones solo se pueden configurar a nivel de entidad:

** *: Texto que se incluirá como prefijo en el asunto de las notificaciones de correo electrónico.
`Delay to send email notifications``Enable notifications by default`:Retraso opcional en el envío inicial de notificaciones.
*  *: Si está habilitado, un usuario se establece automáticamente para recibir notificaciones en ciertos casos, como cuando se le asigna un ticket.

Los campos que no estén definidos, se heredarán por defecto de la entidad padre.