> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/rules/business-rules-for-tickets.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Reglas de negocio para tickets

## Reglas de negocio para tickets

Se encuentra disponible un mecanismo para modificar automáticamente los atributos de un ticket cuando este se abre o se actualiza.

Los criterios disponibles incluyen todos los atributos del ticket (título, descripción, estado, categoría, urgencia, impacto, prioridad, fuente de solicitud, tipo de activo, grupo/usuario/ubicación del solicitante, asignado a proveedor/grupo/técnico, tipo de activo, Entidad), así como otros relacionados con los recolectores de correo electrónico (encabezados...).

Las acciones posibles son modificar ciertos atributos del ticket (estado, categoría, urgencia, impacto, prioridad, grupo/usuario/ubicación del solicitante, asignado a proveedor/grupo/técnico). También es posible asignar un ticket a un equipo según los datos presentes en el ticket (asignación basada en dirección IP, nombre completo y dominio, dirección MAC) o incluso enviar una solicitud de validación.

!!! info
    Tenga en cuenta que solo los campos modificados se pasan al motor de reglas. Para los tickets, los siguientes campos siempre se pasan además de aquellos que se han modificado:

    * **`entities_id`**
    * **`global_validation`**
    * **`priority`**
    * **`List of actors`** (solicitante, observador, asignado a)

Cuando se utiliza GLPI en modo multi-entidad, las reglas de negocio para los tickets pueden ser recursivas, lo que significa que se pueden definir en una entidad aplicándose a la propia entidad y a sus sub-entidades.

Hay tres pestañas disponibles:

* **reglas aplicadas (nombre de la entidad)**: todas las reglas de las entidades principales ejecutadas (solo si tiene el permiso *Reglas de negocio (padre)* sobre el permiso *Reglas de negocio para tickets (entidad)*);
* **reglas locales**: la lista de reglas definidas para la entidad actual;
* **reglas aplicables en sub-entidades**: todas las reglas aplicadas después de las de la entidad actual.

!!! warning
    Caso especial para los campos Urgencia e Impacto

    Si define una urgencia y/o un impacto mediante una regla de negocio, también debe considerar agregar la acción *Recalcular prioridad* para que se base en los campos que acaba de definir.

***

### **Criterios disponibles (específicos de Ticket)**

| Nombre                  | Descripción                                                                            | Clave                        | Operador                                                                                                                                                                                                  |
| ----------------------- | -------------------------------------------------------------------------------------- | ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tipo de ticket             | incidente o solicitud                                                                    | `type`                       | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Mail Collector          | Recolector de correo                                                                         | `_mailgate`                  | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Encabezado X-Priority del correo | Encabezado X-Priority del correo                                                                 | `_x-priority`                | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Encabezado Mail From        | Encabezado Mail From                                                                       | `_from`                      | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Encabezado de asunto de correo     | Encabezado de asunto de correo                                                                    | `_subject`                   | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Cabecera Reply-To del correo    | Cabecera reply-to del correo                                                                   | `_reply-to`                  | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Encabezado In-Reply-To del correo | Encabezado in-reply-to del correo                                                                | `_in-reply-to`               | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Encabezado Para del correo          | Encabezado Para del correo                                                                         | `_to`                        | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| SLAs TTR                | Identificador de SLA TTR                                                                     | `slas_id_ttr`                | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| SLAs TTO                | Identificador de SLA TTO                                                                     | `slas_id_tto`                | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| OLAs TTR                | Identificador de OLA TTR                                                                     | `olas_id_ttr`                | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| OLAs TTO                | Identificador de OLA TTO                                                                     | `olas_id_tto`                | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Ubicación del solicitante      | Ubicación del solicitante                                                                     | `_locations_id_of_requester` | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`, `is under`, `is not under` |
| Element Location        | Item Location                                                                          | `_locations_id_of_item`      | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`, `is under`, `is not under` |
| Ticket Location         | Ticket Location                                                                        | `locations_id`               | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`, `is under`, `is not under` |
| Código de ubicación           | Código de ubicación (del ticket)                                                              | `_locations_code`            | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Validación              | Estado de validación                                                                      | `global_validation`          | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |
| Paso de validación         | Nombre (id) del paso de validación: se define si una validación se acepta o se rechaza. | `_validationsteps_id`        | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expresison matches`, `regular expression does not match`, `exists`, `does not exist`                             |

### **Acciones disponibles (específicas para tickets)**

| Nombre                   | Descripción                                                                                                                    | Clave                      | Acciones                                     |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------ | -------------------------- | -------------------------------------------- |
| Tipo de ticket            | Cambiar el tipo de ticket (incidente, solicitud)                                                                                     | `type`                     | `Assign`                                     |
| Proyecto                | Vincular el ticket a un proyecto existente                                                                                         | `assign_project`           | `Assign`, `Add`, `Assign regex result`       |
| SLAs TTR               | Vincular a un SLA de Tiempo para Responder (Time To Respond)                                                                   | `slas_id_ttr`              | `Assign`                                     |
| SLAs TTO               | Vincular a un SLA de Tiempo para Asumir (Time To Own)                                                                         | `slas_id_tto`              | `Assign`                                     |
| OLAs TTR               | Vincular a un OLA de Tiempo para Responder (Time To Respond)                                                                   | `olas_id_ttr`              | `Assign`                                     |
| OLA TTO               | Vincular a un SLA de Tiempo de Asignación (Time To Own)                                                                                                      | `olas_id_tto`              | `Assign`                                     |
| TTR                    | Establece el valor de *tiempo\_para\_resolver* del ticket en nulo. Solo funciona si este valor se asigna manualmente, sin una asociación de SLA. | `time_to_resolve`          | `Delete`                                     |
| TTO                    | Establece el valor de *time\_to\_own* del ticket en nulo.                                                                                | `time_to_own`              | `Delete`                                     |
| TTR interno           | Establece el valor de *internal\_time\_to\_resolve* del ticket en nulo.                                                                  | `internal_time_to_resolve` | `Delete`                                     |
| Tiempo de respuesta interno | Establece el valor de tiempo para\_resolver el\_ticket como nulo. | `internal_time_to_own`     | `Delete`                                     |
| Ubicación               | Establece la ubicación asociada con el ticket                                                                                    | `locations_id`             | `Assign`, `Copy from user`, `Copy from item` |
| Contrato               | Asociar un contrato                                                                                                           | `assign_contract`          | `Assign`, `Assign regex result`              |


---