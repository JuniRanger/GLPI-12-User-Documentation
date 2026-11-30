> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tabs/satisfaction-survey.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Encuesta de satisfacción

Se activa una encuesta de satisfacción cuando el estado del ticket se establece en *Closed* y transcurre el retraso de activación. Este retraso de activación se parametriza a nivel de Entidad (consulte [Delegar la administración a nivel de Entidad](https://help.glpi-project.org/glpi-12/administration/entities.md)).

!!! info
    La tarea automática que activa la encuesta debe estar activada.

Cuando el ticket se cierra, se puede enviar una notificación al solicitante que incluya un enlace a la encuesta de satisfacción. El solicitante también tendrá acceso a la encuesta desde el formulario del ticket en la pestaña `Satisfaction`.

El solicitante puede entonces seleccionar el nivel de satisfacción (de 0 a 10 según la configuración deseada, representado en estrellas) sobre la solución del ticket. También se puede agregar un comentario.

Las estadísticas sobre las encuestas están disponibles en [estadísticas](https://help.glpi-project.org/glpi-12/assistance/statistics.md).

!!! info

    * El solicitante **puede cambiar la respuesta** a la encuesta de satisfacción dentro de un **plazo de 12 horas** después de la primera respuesta.
    * Se puede enviar una notificación cuando se genera la encuesta de satisfacción, así como en cada respuesta a dicha encuesta.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/YuLAkeAxsmXekeejoqWF/satisfaction_survey_ticket.png" alt=""><figcaption><p>Ejemplo de una encuesta de satisfacción</p></figcaption></figure>

## Configuración de la encuesta de satisfacción (tickets o cambios):

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-581c611ba7130d441aff8b6a3341e984e9d0a1c4%2Fimage%20(15).png?alt=media" alt=""><figcaption><p>Configure su encuesta de satisfacción</p></figcaption></figure>

Vaya a **`Administration`** > **`Entity`** > *Mi\_Entidad* > **`Assistance`** > **`Configuring the satisfaction survey: Tickets`** *(o cambios según sea necesario)*:

* **Configuración de la encuesta de satisfacción**: Externa o interna (si es externa, aparecerá un campo de URL para indicar la URL de la encuesta);
* **Crear encuesta después de**: Enviar un correo electrónico después de que se haya resuelto el ticket (lo antes posible hasta 90 días);
* Tasa para activar la encuesta**: Desactivada al 100 %;
* **Duración de la encuesta**: Duración que la encuesta estará activa (sin especificar a 100 días);
* **Tasa máxima**: Puntuación máxima permitida (1 a 10);
* **Tasa predeterminada**: Número predeterminado ingresado al recibir la encuesta;
* **Comentario obligatorio si la puntuación es <= a**: 1 a 10;
* **Para tickets cerrados después de**: Indique una fecha para comenzar a enviar encuestas;

!!! tip
    La encuesta puede ser interna (formulario de satisfacción de GLPI) o delegada a una herramienta de terceros. Para cada Entidad, se puede definir la fecha de la encuesta (retraso después del cierre del ticket) así como la tasa de la encuesta a generar. Para evitar que los tickets antiguos se tengan en cuenta al activar la encuesta, un campo *Para Tickets Cerrados Después De* contiene la fecha de activación para saber qué tickets deben tenerse en cuenta. De hecho, si las encuestas se reactivan después de un tiempo de desactivación, este campo debe configurarse para excluir los tickets antiguos. Para encuestas externas, la URL de la encuesta se puede generar automáticamente utilizando las etiquetas definidas a continuación.

**Lista de etiquetas disponibles para la URL de la encuesta:**

| ETIQUETA                | Nombre                                                      |
| ----------------------- | --------------------------------------------------------- |
| `[TICKET_ID]`           | Ticket id                                                 |
| `[TICKET_NAME]`         | Nombre del ticket                                         |
| `[TICKET_CREATEDATE]`   | Fecha de creación del ticket                                      |
| `[TICKET_SOLVEDATE]`    | Fecha de resolución del ticket                                    |
| `[TICKET_PRIORITY]`     | ID de prioridad del Ticket                                 |
| `[TICKET_PRIORITYNAME]` | Nombre de prioridad del Ticket                              |
| `[ITILCATEGORY]`        | ID de categoría ITIL                                      |
| `[ITILCATEGORY_NAME]`   | Nombre de categoría ITIL                                  |
| `[SOLUTIONTYPE_ID]`     | ID de tipo de solución                                    |
| `[SOLUTIONTYPE_NAME]`   | Nombre de la solución                                     |
| `[REQUESTTYPE_ID]`      | ID de origen de solicitud                                         |
| `[REQUESTTYPE_NAME]`    | Nombre de origen de solicitud (teléfono, mesa de ayuda...)                 |
| `[TICKETTYPE_ID]`       | Tipo de ticket                                               |
| `[TICKETTYPE_NAME]`     | Nombre de tipo de ticket (gestión de incidentes o solicitud de servicio) |
| `[SLA_TTO_ID]`          | ID de TTO (Time To Own / Tiempo hasta la asignación)                                      |
| `[SLA_TTO_NAME]`        | Nombre de TTO (Time To Own / Tiempo hasta la asignación)                                    |
| `[SLA_TTR_ID]`          | TTR ID (Time To Resolve)                                  |
| `[SLA_TTR_NAME]`        | TTR name (Time To Resolve)                                |
| `[SLALEVEL_ID]`         | SLA level ID                                              |
| `[SLALEVEL_NAME]`       | Name of SLA level                                         |

!!! info
    Otra pestaña también le permite ver las encuestas de satisfacción para los cambios, incluyendo las mismas opciones que para los tickets.


---