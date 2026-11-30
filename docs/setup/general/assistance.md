[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/assistance.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Asistencia

Esta pestaña permite la gestión de la sección de asistencia de GLPI.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/qVvMNzPn3nJSljI3Wcaq/config_general_assistance.png" alt=""><figcaption><p>Vista global de la configuración de asistencia</p></figcaption></figure>

***

## Configuración básica

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/EDtDmPFO9TiQObZs9ur0/basics_info_assistance.png" alt=""><figcaption><p>Configurar el módulo de asistencia</p></figcaption></figure>

* **Paso para las horas (en minutos)**: cantidad de minutos entre cada paso en las listas desplegables de duración para duraciones inferiores a una hora. Ejemplo: 5 minutos muestra 5, 10, 15, 20, ..., 55, 60.
`max_upload_size`* Límite predeterminado de tamaño de archivo importado por el receptor de correo electrónico**: tamaño máximo de archivo permitido para la importación por parte del recolector. Esto debe ajustarse al mismo tiempo que la opción de tamaño máximo de archivo en la pestaña de administración y la directiva PHP. **.
* **Por defecto, un software puede estar asociado a un ticket.**: permite asociar un software con un Ticket de forma predeterminada.
* **Mostrar información personal en el nuevo formulario de ticket (interfaz simplificada)**: muestra el nombre, el número de teléfono y la ubicación del usuario. Si es necesario, **Editar** El botón redirige a la pestaña principal de preferencias del usuario.
* **Permitir seguimientos anónimos (receptor)**: permite a un usuario que no está presente en GLPI responder a un correo electrónico de GLPI.
* **Límite de los plazos para la planificación**: rango de tiempo mostrado en la pantalla de programación.
* **Título predeterminado al añadir un documento a un ticket**: permite definir una clasificación predeterminada para los documentos que se suben a un ticket.
* **Conserve los tickets al eliminar hardware del inventario.**: si está habilitado, los tickets asociados a un elemento de equipo que se está eliminando se conservarán. De lo contrario, se eliminarán junto con el equipo.
* **Permitir la creación de tickets anónimos (receptor)**: la creación de tickets anónima está deshabilitada de forma predeterminada. Habilitar esta opción es necesario al utilizar un recolector de correo electrónico para permitir que los usuarios que no están reconocidos por GLPI creen tickets.
* **Planificar los días de trabajo**: permite indicar los días laborales (afectará los SLA).

***

## **Matriz de cálculo para priorizar**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/71UVPWfDG8nDBnvMt84A/matrix_calcul_priority.png" alt=""><figcaption><p>Defina los niveles de prioridad de los tickets según el impacto.</p></figcaption></figure>

La matriz de definición de prioridades permite definir las prioridades de los Tickets en función de los niveles de impacto y urgencia. La disponibilidad de estos niveles en la aplicación también puede definirse, pero el nivel "Medio" no puede eliminarse.