> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/manage-my-preferences/manage-my-preferences.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Administrar mis preferencias

Las preferencias de usuario son accesibles desde la pestaña `Preferences` del formulario de usuario haciendo clic en su nombre en la parte superior derecha de la interfaz, desde cualquier página.

Cada usuario autenticado tiene la capacidad de modificar sus preferencias si cuenta con el derecho de actualización `Customize` en su Perfil.

!!! info
    Estas opciones anulan las opciones predeterminadas definidas en la configuración general. Para obtener más información sobre las opciones disponibles, consulte la [documentación de configuración general](https://help.glpi-project.org/glpi-12/setup/general/general_configuration.md).

***

## Pestaña principal

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-1c8d5d6e205308152574f7426c587ec25541d16b%2Fsettings.png?alt=media" alt=""><figcaption><p>Pantalla del formulario de usuario</p></figcaption></figure>

Aquí, el usuario puede modificar la información personal habitual:

* Apellido
* Nombre
* Dirección de correo electrónico
* Números de teléfono
* Ubicación
* Idioma
* ...

!!! info
    Algunos campos no se pueden modificar si provienen de un directorio LDAP.

Un usuario puede agregar direcciones de correo electrónico y seleccionar la dirección predeterminada, que se utilizará para el envío de notificaciones.

También pueden especificar ciertos comportamientos predeterminados de la aplicación, como el perfil y la entidad seleccionados. También pueden desactivar las notificaciones para las acciones que realizan.

Dependiendo de los perfiles, el usuario experimentado también puede elegir salir del modo normal de aplicación. En el modo de depuración, GLPI muestra errores, todos los valores de las variables, consultas SQL, etc. Es útil activar este modo en caso de un mal funcionamiento de GLPI. Por lo tanto, se puede comunicar la máxima información a los desarrolladores. Este modo también permite obtener información adicional sobre diferentes objetos en una pestaña específica (notificaciones, etc.). Desde la barra de herramientas de depuración que se muestra en la parte inferior de la página, también puede exportar un archivo JSON con el tiempo de ejecución, las consultas SQL y el desglose de tiempos de la página y sus solicitudes AJAX, lo cual es útil para compartir con el soporte al reportar un problema de lentitud.

!!! info
    Tenga en cuenta que la sección Clave de acceso remoto le permite regenerar la clave de seguridad utilizada para acceder a los feeds privados ofrecidos por GLPI. Actualmente, los feeds de planificación ICAL y WEBCAL están protegidos por esta clave de seguridad que está incrustada en la URL.

***

## Autenticación de dos factores (2FA)

`MFA (Multi Factor Authentication)` ya es nativa en GLPI. Le permite asegurar el acceso a su cuenta mediante doble autenticación. Después de ingresar su contraseña, deberá ingresar el código de acceso proporcionado por su aplicación (Free OTP, Authy, Authenticator, etc.).

* Primero, debe descargar una aplicación como *Authy*
* Vaya a sus preferencias en la esquina superior derecha
* Haga clic en **mis preferencias > Autenticación de dos factores (2FA)**
* Abra su aplicación de autenticación
* Haga clic en "+" (o nuevo, agregar, etc., según la aplicación que haya elegido) y escanee el código QR (si no puede escanear el código QR, puede ingresar el código directamente)

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-54ae066fd0c6723dc80f50666605440427bc0060%2Fsettings-2fa.png?alt=media" alt=""><figcaption><p>Pantalla de MFA</p></figcaption></figure>

* Aparece un código en su aplicación, ingréselo en el campo designado en el lado de GLPI
* Haga clic en **Verify**.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-656518cb6bc8500470647830477b1e1ba6662c62%2Fsettings-2fa-validated.png?alt=media" alt=""><figcaption><p>Pantalla de validación de MFA</p></figcaption></figure>

* Su MFA ya está activado

!!! info
    Conserve sus códigos de respaldo. Si su aplicación no está accesible, puede usar estos códigos para acceder a GLPI.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-31abd6e9649c867c81ac76019fe3d3621cebdaf9%2Fsettings-2fa-codes.png?alt=media" alt=""><figcaption><p>MFA - Código de respaldo</p></figcaption></figure>

* En esta pestaña, puedes deshabilitar tu MFA (tus códigos se perderán y tendrás que repetir el procedimiento anterior para reactivarlo)
* También puedes regenerar los códigos de respaldo (los códigos de respaldo antiguos se sobrescribirán)

***

## Sesiones

La pestaña Sesiones enumera todas las sesiones de usuario y te permite revocar una sesión específica o todas a la vez.

Información mostrada:

* **Tipo**: tipo de conexión (p. ej., navegador)
* **Usuario**: nombre de usuario
* **Detalles**: información adicional del navegador (p. ej., Microsoft Edge 151.0 - Windows 10)
* **Dirección IP**: dirección IP desde la cual se originó la conexión
* **Login**: hora de la conexión inicial
* **Última actividad**: hora de la última actividad detectada
* **Estado**: estado de la conexión
* **Acciones**: revocar sesión

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-3288d3af7ec5b8c1b622ab6809a351f253654fef%2Fsessions-en.png?alt=media" alt=""><figcaption><p>Lista de sesiones</p></figcaption></figure>

***

## Personalización

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-4e8abbdecaf42c69544c09ed8e375806ec7ac8a1%2Fsettings-customisation.png?alt=media" alt=""><figcaption><p>Pantalla de personalización de preferencias de usuario</p></figcaption></figure>

La sección de personalización está dividida en varias partes. En esta sección, las modificaciones afectan el comportamiento de su interfaz. Puede personalizar:

### Personalización general

* **Idioma**: cambie el idioma de su interfaz (el idioma de esta sección tiene prioridad si se define otro idioma en los valores predeterminados de la configuración general)
* **Orden de visualización de apellido y nombre**: *Apellido, Nombre* o *Nombre, Apellido*;
* **Resultados a mostrar por página**: número de filas que se muestran en las listas, en incrementos de 5;
* **Mostrar el nombre completo del desplegable de árbol en las entradas desplegables**: muestra la ruta completa de los desplegables de árbol (por ejemplo, `Parent > Child`) en las entradas desplegables (Sí / No);
* **Mostrar contadores**: muestra el número de elementos en los nombres de las pestañas (Sí / No). Este campo se oculta si la opción está configurada como *Nunca* en la configuración general;
* **Conservar dispositivos al purgar un elemento**: cuando se purga un elemento, sus componentes se conservan en lugar de eliminarse (Sí / No);
* **Resultados para mostrar en la página de inicio**: número de elementos que se muestran en las listas de la página de inicio (0 a 30);
* **Delimitador CSV**: separador utilizado para las exportaciones CSV (`;` o `,`);
* **Diseño de página**: *Horizontal (menú en el encabezado)* o *Vertical (menú en la barra lateral)*;
* **Habilitar alto contraste**: habilita una visualización de alto contraste (Sí / No);
* **Pestaña central predeterminada**: pestaña que se abre al llegar a la página de inicio (*Panel de control*, *Vista personal*, *Vista de grupo*, *Vista global*, *Fuente RSS*);
* **Mostrar el formulario de búsqueda encima de los resultados**: muestra los criterios de búsqueda encima de las listas (Sí / No);
* **Formato de fecha**: orden de visualización del día, mes y año;
* **Formato de número**: separadores de miles y decimales (por ejemplo, `1,234.56`);
* **Ir al elemento creado después de la creación**: después de agregar un elemento, muestra su formulario en lugar de regresar a la página anterior (Sí / No);
* **Mostrar el nombre completo del menú desplegable en árbol en los resultados de búsqueda**: lo mismo en los resultados de búsqueda (Sí / No);
* **Mostrar ID de GLPI**: muestra el ID del elemento junto a su nombre (Sí / No);
* **Notificaciones para mis cambios**: recibir notificaciones de las acciones que usted mismo realice (Sí / No);
* **Fuente de exportación a PDF**: fuente utilizada para las exportaciones a PDF;
* **Paleta de colores**: tema de color de la interfaz, aplicado inmediatamente para la vista previa;
* **Diseño del campo de texto enriquecido**: *En línea (sin barras de herramientas)* o *Clásico (barra de herramientas en la parte superior)*;
* **Zona horaria**: zona horaria utilizada para mostrar las fechas. Si las zonas horarias no están habilitadas en el servidor, un mensaje indica el comando que se debe ejecutar (`php bin/console database:enable_timezones`);
* **Orden de la línea de tiempo**: *Orden natural (elementos antiguos arriba, recientes abajo)* o *Orden inverso (elementos antiguos abajo, recientes arriba)* para la línea de tiempo de los tickets, problemas y cambios;
* **Mostrar la paginación de búsqueda arriba de los resultados**: muestra la paginación arriba de las listas, además de en la parte inferior de la página (Sí / No).

!!! info
    El valor para el número de resultados por página que se muestra aquí no puede exceder el valor máximo definido en las opciones generales de visualización.

### Personalización de asistencia y colores de prioridad

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/LyHxCFXPcanxtgZG98pA/userprefs-custom-assistance.png" alt=""><figcaption><p>Pantalla de personalización de asistencia según las preferencias del usuario</p></figcaption></figure>

* **Seguimientos privados por defecto**: los nuevos seguimientos se marcan como privados (Sí / No);
* **Tareas privadas por defecto**: las nuevas tareas se marcan como privadas (Sí / No);
* **Estado de tareas por defecto**: estado preseleccionado para las nuevas tareas (*Información*, *Por hacer*, *Hecho*);
* **Actualizar automáticamente los datos (lista de tickets, kanban de proyectos) en minutos**: actualiza automáticamente la lista de tickets, el kanban de proyectos y los tableros en el intervalo seleccionado (*Nunca* a 30 minutos);

!!! info
    Solo se actualizan estas vistas: el formulario de ticket no lo hace, por lo que no se pierde un seguimiento o una tarea que se esté redactando.

* **Preseleccionarme como solicitante para los nuevos elementos ITIL**: al crear un ticket, un problema o un cambio, se le preselecciona como solicitante. Luego puede seleccionar a otras personas o grupos si tiene los permisos necesarios (Sí / No);
* **Añadirme como técnico al agregar una solución a un ticket**: cuando añade una solución a un ticket, se convierte en un técnico asignado si no lo era ya (Sí / No);
* **Visualización de la fecha de la cronología**: las fechas de la cronología se muestran como *Relativa* (por ejemplo, "hace 2 horas", la fecha exacta se muestra al pasar el cursor) o *Precisa*.
* **Mostrar nuevos tickets en la página de inicio**: muestra la lista de tickets con el estado *Nuevo* en la pestaña *Vista global* de la página de inicio (Sí / No). Requiere permisos de lectura en los tickets;
* **Fuentes de solicitud por defecto**: fuente de solicitud preseleccionada al crear un ticket;
* **Estado de tareas planificadas por defecto**: estado preseleccionado para las tareas planificadas;
* **Preseleccionarme como técnico para los nuevos elementos de ITIL**: al crear un ticket, un problema o un cambio, usted se preselecciona como el técnico asignado. Requiere el permiso **`To be in charge of a ticket`**, incluso para problemas y cambios (Sí / No);
* **Agregarme como técnico al agregar un seguimiento de ticket**: cuando agrega un seguimiento público a un ticket, se convierte en un técnico asignado si no lo era antes (Sí / No);
* **Diseño de los botones de acción**: elija cómo se muestran las acciones en la parte inferior de la línea de tiempo de un ticket, un problema o un cambio. *Fusionado*: un solo botón, con las otras acciones (tarea, solución, etc.) disponibles en una lista desplegable. *Dividido*: un botón separado por acción;

!!! info
    Las opciones **`Add me as a technician when adding a ticket follow-up`** y **`Add me as a technician when adding a ticket solution`** solo se aplican a los tickets.

Puede modificar los colores de prioridad. Esto cambiará todos los colores para:

* Ticket* Incidentes* Cambios

Haga clic en el color que desea modificar y seleccione el que mejor se adapte a sus necesidades. Puede seleccionar un color ya definido, ya sea usando el selector de colores o con el código hexadecimal si lo conoce (#000000)

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/mMecXwURRZ6eb2oebKtD/userprefs-custom-priority-colors.png" alt=""><figcaption><p>Pantalla de personalización del color de prioridad según las preferencias del usuario</p></figcaption></figure></div>

### Progresión de la fecha de vencimiento

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/pKcWQ4tpTdBLRquukdC4/userprefs-custom-date-progression.png" alt=""><figcaption><p>Pantalla de personalización de la progresión de la fecha según las preferencias del usuario</p></figcaption></figure></div>

Cuando agrega un [nivel de servicio](broken://pages/zstGmhQ6wGnRG7Dtfq24), puede definir:

* **Los colores de los diferentes estados** (Puede seleccionar un color ya definido, ya sea usando el selector de color o con el código hexadecimal si lo conoce (#000000))
* **El umbral del estado de advertencia** (es posible configurar el umbral en **porcentaje**, **horas** o **días**)
* **El umbral del estado crítico** (es posible configurar el umbral en **porcentaje**, **horas** o **días**)

### Dashboards

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/CYU29PVcQqu1o0iRbFBn/userprefs-custom-dashboards.png" alt=""><figcaption><p>Pantalla de personalización del tablero de preferencias de usuario</p></figcaption></figure>

Puede configurar un tablero predeterminado para:

1. Predeterminado para central (página de inicio)
2. Predeterminado para Asistencia
3. Predeterminado para Activos
4. Predeterminado para Ticket (minitablero)

* Para las primeras tres opciones, puede seleccionar el tablero de su elección, incluidos aquellos que haya agregado.
* Para la última opción, ticket (minitablero), puede desactivarlo o mostrar el minitablero en la pestaña de ticket.

### Notificaciones

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lvzFCzszi84OWJP8Baw9/userprefs-custom-notifications.png" alt=""><figcaption><p>Pantalla de personalización de notificaciones de preferencias de usuario</p></figcaption></figure>

Puede definir si GLPI muestra notificaciones ante cambios (actualización de ticket, tarea agregada, etc.). Puede definir si estas deben mostrarse en:

* Arriba a la izquierda
* Arriba a la derecha
* Abajo a la izquierda
* Abajo a la derecha

***

## Sustitutos autorizados

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-27187dc0c5fdf972160b17fb765a7a11d72faadc%2Fsettings-substitutes.png?alt=media" alt=""><figcaption><p>Pantalla de personalización para agregar anulaciones autorizadas en las preferencias de usuario</p></figcaption></figure>

Esta opción le permite delegar la validación de tickets a una o más personas (los grupos no están disponibles aquí) durante un cierto período. Simplemente seleccione las fechas para las cuales desea delegar su validación y seleccione el o los usuarios deseados. Si no selecciona una fecha de fin, los usuarios podrán aprobar tickets hasta que revoque manualmente este derecho.

***

## Vista personal

Enumera las vistas personalizadas definidas en objetos por el usuario. En particular, le permite eliminar vistas personales definidas para regresar a las vistas globales.


---