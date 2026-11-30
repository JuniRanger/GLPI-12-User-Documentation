[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/default_values.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Valores predeterminados

Esta pestaña le permite configurar las preferencias de visualización predeterminadas. Estas pueden ser modificadas para cada usuario (ver [gestión de preferencias](broken://pages/LOLrF1HdlNWsNH0Z0kPj)).

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/rcDL4oVYVAbh8wDIThDH/default_values.png" alt=""><figcaption></figcaption></figure>

***

### Personalización

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/YCVJjeXqA3KfRJOfF2I9/default_values_general.png" alt=""><figcaption></figcaption></figure>

* **Idioma predeterminado**: El idioma que se utilizará en la interfaz de GLPI.
* **Mostrar el orden de los apellidos y los nombres**: Permite mostrar los nombres como *Apellido, Nombre* o *Nombre, Apellido*.
* **Resultados a mostrar por página**: El número de resultados que se muestran en la lista de resultados de búsqueda. Si un usuario establece un valor superior al especificado en la configuración general, estará limitado al valor de la configuración general.
* **Mostrar el nombre completo del elemento en los campos de entrada desplegables.**Muestra el nombre completo de los elementos hijos en una lista desplegable similar a un árbol.
`Items`* Mostrar contadores**: Si está habilitado, el número de elementos se mostrará junto a ciertos nombres de pestañas, como el ** tab en un Ticket.
* **Mantener los dispositivos al eliminar un elemento**: Si está habilitado, los componentes vinculados a un elemento que se está eliminando permanentemente pueden conservarse. De lo contrario, se eliminarán junto con el elemento.
* **Resultados a mostrar en la página de inicio**: El número de elementos que se mostrarán en las tablas de Ticket, Cambio y Problema en la página de inicio. Si esta configuración se establece en 0, solo se mostrarán los encabezados de las tablas, pero podrá acceder a su contenido correspondiente haciendo clic en el nombre de la tabla.
`,``;`Delimitador CSV* : Carácter para delimitar campos en una exportación CSV (** o **).
* **Diseño de página**: Permite mostrar el menú principal*horizontal - menú en la cabecera* o *vertical - menú en la barra lateral*).
* **Activar alto contraste**: Mejora la legibilidad de la interfaz de GLPI para usuarios con discapacidades visuales. Esta función tiene como objetivo **mejorar la accesibilidad de GLPI** y proporcionar una mejor experiencia de usuario para todos.
* **Pestaña central predeterminada**: Permite mostrar una pestaña específica en la página principal.
  * Panel de control
  * Perspectiva personal
  * Vista del grupo
  * Vista global
  * Alimentación RSS
* **Mostrar el formulario de búsqueda arriba de los resultados**: Muestra la barra de búsqueda de forma permanente. Por defecto, está oculta y aparece cuando haces clic. *Buscar.*
* **Formato de fecha**: Formato para mostrar fechas (YYYY-MM-DD / DD-MM-YYYY / MM-DD-YYYY).
* **Formato numérico**: Formato para mostrar números (1 234,56 / 1.234,56 / 1 234,56 / 1234,56 / 1234.56).
* **Ir al elemento creado después de su creación**: Si está habilitado, el usuario será redirigido al formulario de modificación del elemento después de su creación. De lo contrario, permanecerá en el formulario del nuevo elemento para añadir más información.
* **Mostrar el nombre completo del menú desplegable de árbol en los resultados de búsqueda**: Permite **identificación más precisa de los elementos que se muestran en las listas y en los resultados de búsqueda**, especialmente cuando varios objetos tienen nombres similares.

  Cuando esta opción es **habilitado**, GLPI muestra **ruta completa (o nombre completo jerárquico)** de los elementos. Por ejemplo:

`Computer 01`Sin la opción: `Location > IT Department > Computer 01`
    *  Con la opción: *
* **Mostrar el ID de GLPI**Agrega el ID de GLPI después del nombre en el formulario de modificación del elemento.
* **Notificaciones sobre mis cambios**: Recibir notificaciones sobre las acciones realizadas por el usuario autenticado. Esto no se aplica a la creación de tickets, para la cual siempre se envía una notificación (prueba de creación).
* **Fuente de exportación a PDF**: La fuente utilizada al generar exportaciones en formato PDF.
* **Paleta de colores**: Permite seleccionar un tema entre las opciones propuestas.
* **Diseño del campo de texto enriquecido**: Al escribir, permite especificar si la barra de formato está integrada (sin barra de herramientas) o clásica (barra de herramientas en la parte superior). Si elige la opción integrada, la barra aparecerá al principio de la línea o cuando se seleccione el texto para formatear.
* **Zona horaria**Permite seleccionar la zona horaria predeterminada (puede modificarse en las preferencias del usuario).
* **Orden cronológico**Permite mostrar el orden de los eventos durante las transacciones (por ejemplo, en los tickets).
  * Orden natural: entradas antiguas en la parte superior, entradas recientes en la parte inferior
  * Orden inverso: entradas antiguas en la parte inferior, recientes en la parte superior
* **Mostrar la paginación de búsqueda por encima de los resultados**Sí / No

***

### Asistencia

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-a89ff26b585d399d8d59475bf40242ce3d01e928%2Fdefault_values_assistance%20(1)%20(1).png?alt=media" alt=""><figcaption></figcaption></figure>

* **Seguimiento privado por defecto**Si está habilitado, las notificaciones de seguimiento se seleccionan previamente como privadas (solo los perfiles con el derecho correspondiente podrán ver las notificaciones de seguimiento privadas).
* **Tareas privadas de forma predeterminada**: Si está habilitado, las tareas se seleccionan previamente como privadas (solo los perfiles con el derecho correspondiente podrán ver las tareas privadas).
* **Estado de la tarea por defecto**: Estado predefinido para las tareas.
* **Actualiza automáticamente los datos (lista de tickets, tablero Kanban del proyecto) en minutos.**: Actualiza automáticamente la información en la lista de tickets y en el Kanban. Nunca, o elige un período de tiempo entre 1 y 30.
* **Seleccione mi perfil como solicitante al crear un ticket**: El usuario que ha iniciado sesión se asignará automáticamente como solicitante del ticket al crearse.
* **Agrega mi perfil como técnico al añadir una solución al ticket.**: Una vez que el ticket se resuelva, el usuario que ha iniciado sesión se asignará automáticamente como técnico. Esta opción añade al usuario a otros usuarios que ya están asignados.
* **Mostrar la fecha en la línea de tiempo**: Permite mostrar horas precisas (fecha + hora + minuto) o horas relativas (muestra un retraso, por ejemplo, 3 semanas atrás).
* **Mostrar los nuevos tickets en la página de inicio**: Si el usuario autenticado tiene permiso para ver todos los tickets, se mostrará una tabla que enumera todos los tickets con el estado "Nuevo". *Resumen* pestaña de la página de inicio.
* **Solicitar fuentes por defecto**: Fuente de solicitud preseleccionada para nuevos tickets.
* **Las tareas planificadas indican por defecto**Asigna un estado a las tareas programadas (Información / Pendientes / Completadas).
* **Seleccione mi perfil como técnico al crear un ticket.**: El usuario que ha iniciado sesión se asignará automáticamente al ticket al crearse. Esto solo aplica a los usuarios que pueden ser asignados a tickets.
* **Agrega mi perfil como técnico al crear un seguimiento de un ticket.**: Cuando se añade una nueva tarea, el usuario que ha iniciado sesión se asignará automáticamente al ticket. Esta opción añade al usuario a otros usuarios que ya están asignados.
* **Diseño del botón de acción**: Combina o divide acciones para tickets, cambios o problemas.

### Colores de prioridad

Puede personalizar el color de cada prioridad:

* Muy bajo
* Bajo
* Medio
* Alto
* Muy alto
* Principal

***

## **Progreso de fechas de vencimiento**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/12MKE6dNdBEH0hLPOQit/default_values_date_progression.png" alt=""><figcaption></figcaption></figure>

Permite definir los colores que se aplicarán en la barra de progreso de un objeto. Estos diferentes estados dependen de los umbrales definidos (umbral del estado de advertencia y umbral del estado crítico) en porcentaje, horas o días.

***

### Paneles de control

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/MqhoXC1kg8G965nErlow/default_values_dashboard.png" alt=""><figcaption></figcaption></figure>

Configure los paneles de control predeterminados para la página de inicio (principal), el módulo de soporte, el módulo de activos y, por encima de la lista de resultados de búsqueda de tickets (paneles de control mini).

***

### Notificaciones

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Kx9HmBTTecRM7pCDRKj2/default_values_notifications.png" alt=""><figcaption></figcaption></figure>

* **Habilitar notificaciones**Deshabilitar las notificaciones predeterminadas en la configuración de los actores en los objetos de ITIL, con la posibilidad de sobreescribirlas. Deshabilitar todas las notificaciones en todos los demás objetos, sin la posibilidad de sobreescribirlas.
* **Ubicación de la notificación**:
  * Parte superior izquierda
  * Arriba a la derecha
  * Parte inferior izquierda
  * Parte inferior derecha