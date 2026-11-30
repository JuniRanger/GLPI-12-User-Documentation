> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/welcome-to-glpi-12/interfaces.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Tipos de interfaces

!!! info
    La elección de la interfaz predeterminada, así como la visibilidad de los diferentes módulos, se pueden configurar en los perfiles o desde [las preferencias del usuario](broken://pages/LOLrF1HdlNWsNH0Z0kPj).

## Interfaz estándar <a href="#standard_interface" id="standard_interface"></a>

Esta es la interfaz principal de la aplicación. Todos los módulos están disponibles, pero existen límites según la configuración del perfil.

![GLPI standard interface](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-02c8e0925dd9f45b2f1500d6ebe13e409632fc32%2Fstandart-interface-en.png?alt=media)

La página de inicio de la interfaz estándar proporciona una vista de resumen para un acceso rápido a los elementos activos (tickets, notas, planificación, contratos, etc.).

Está dividida en 5 vistas:

* *Tablero*

  > Un tablero personalizable
* *Vista personal*

  > Muestra los tickets abiertos, rechazados, por procesar, por aprobar (para los cuales el usuario conectado es el solicitante) o aquellos en los que este usuario tiene una interacción como validador o técnico (pendiente de validación, en curso, por cerrar, en espera). Esta vista también le ofrece los problemas actuales, su agenda y las notas disponibles.
* *Vista de grupo*

  > Ofrece la misma información sobre tickets y problemas que la vista personal, pero utilizando como referencia los grupos a los que pertenece. Dependiendo de su perfil, es posible que tenga o no acceso a los tickets que solicitan sus grupos.
* *Vista global*

  > Ofrece estadísticas sobre los tickets y problemas según su estado y sobre los contratos según su fecha de vencimiento. También ofrece la vista de las últimas incorporaciones de objetos en GLPI. Dependiendo de la configuración utilizada, también se pueden presentar nuevos tickets en esta pestaña.
* *Fuente RSS*

  > Propone el contenido de las fuentes RSS definidas. Las fuentes RSS se administran desde el menú **`Tools`** > **`RSS Feeds`**.
  >
  > <a href="https://help.glpi-project.org/glpi-12/tools/rssfeed.md" class="button secondary" data-icon="wireless">Ir a la fuente RSS</a>

!!! info
    Para las vistas Personal y de grupo, solo se muestran las tablas con información.

!!! info
    Es posible que se muestren dos mensajes de seguridad al iniciar sesión por primera vez después de completar el procedimiento de instalación.

    El primero le pide que cambie las contraseñas de las cuentas creadas por defecto en GLPI, el segundo le pide que elimine el directorio `glpi/install`. También puede haber uno o más mensajes adicionales relacionados con la seguridad o con los cambios necesarios en el esquema de la base de datos.

    Mientras no realice estas operaciones, los mensajes permanecerán.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-da188da4a114a7c814055caebafc11073e778177%2Ferror-message.png?alt=media" alt=""><figcaption></figcaption></figure>

***

## Interfaz simplificada <a href="#simplified_interface" id="simplified_interface"></a>

Es la interfaz más restrictiva de la aplicación y está diseñada para un usuario final más que para un técnico. Por lo tanto, la cantidad de módulos disponibles se reduce al mínimo.

![GLPI simplified interface](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/PE71vtdaxCFEGZY7acXx/simplified_interface.png)

Está destinada a usuarios con permisos muy limitados en la aplicación, como los perfiles integrados de autoservicio y mesa de ayuda. En la configuración predeterminada, un usuario puede, desde esta interfaz, únicamente crear tickets, seguir el procesamiento de sus tickets, hacer reservaciones, ver notas o fuentes RSS públicas (o crear notas o fuentes privadas) y consultar las Preguntas Frecuentes.

La página de inicio ofrece mosaicos como creación de tickets, ver mis tickets, explorar artículos de ayuda, etc. Estos se pueden modificar en **`Administration`** > **`Entity`** > *Mi\_entidad* > **`Helpdesk Home`**


---