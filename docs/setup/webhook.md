[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/webhook.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Webhook

### Descripción

Un **Webhook** es un mecanismo que permite a GLPI enviar automáticamente notificaciones a un sistema externo (como otro software, una API o un servicio web) cuando ocurre un evento en GLPI.

**Ejemplos**: recibir una alerta (en un sistema de mensajería empresarial como Mattermost) cuando se crea un ticket crítico, o sincronizar el inventario con un sistema de facturación (si este proporciona una API para recibir el webhook).

### ¿Cómo funciona?

**Configurar un webhook** en GLPI, especificando el evento que desencadena la acción, el objeto relacionado, la URL de destino y los datos que se van a enviar.

**Cuando ocurre el evento**, GLPI recupera la información, prepara los datos y coloca el webhook en **cola**. Al igual que los tickets habituales de GLPI **Notificaciones**, una acción automática envía entonces la solicitud HTTP a la URL del webhook. **El sistema de destino** luego recibe los datos y puede procesarlos.

### Acceder a la configuración

`Administration`Ir a `Configuration``Webhooks`1.  **> **** **> ****
`+ Add`Haga clic en 2. ****

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/QjoZdKAaCD7WIT1OYe4A/add_webhook.png" alt=""><figcaption><p>Añadir un nuevo webhook</p></figcaption></figure></div>

### Formulario de configuración básica

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/tzsG4l0vPBzcxmLVWbYS/setup_webhook.png" alt=""><figcaption><p>Configurar la información básica</p></figcaption></figure>

* **Nombre**, **Comentarios**, **Activo**, **Categoría**: el webhook se asigna un nombre, un comentario opcional, una categoría, y puede habilitarse o deshabilitarse.
* **Entidad**: determina el alcance del webhook. La entidad en la que se crea el webhook actúa como raíz; seleccionar entidades hijas extiende el webhook a los eventos que ocurren en todas las sub-entidades bajo esta raíz.
* **Tipo de elemento**Especifica el tipo de objeto de GLPI que activa el webhook (por ejemplo, Ticket, Usuario, Ordenador).
* **Evento**: define la acción que se realizará en el tipo de objeto seleccionado para activar el webhook (por ejemplo, creación, actualización, eliminación).
* **Número de reintentos**: define cuántas veces GLPI intentará reenviar el webhook si la solicitud HTTP inicial falla.

### Configuración de destino

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Yq70SgyN9CEeOA9jtms6/webhook_target_information.png" alt=""><figcaption><p>Configurar el objetivo</p></figcaption></figure>

* **URL**: la dirección de destino para el webhook. Se recomienda encarecidamente el uso de HTTPS. Se pueden utilizar etiquetas de marcador de posición del payload o valores de encabezados.
* **Método HTTP**: el método utilizado para enviar la solicitud del webhook;
  * **POST**: los datos del webhook se envían en **cuerpo** en el contexto de la solicitud HTTP, normalmente para crear un nuevo recurso o iniciar una acción en el sistema de destino.
  * **OBTENER**: los datos del webhook se envían en **URL** como parámetros de consulta, transmite información de GLPI al sistema de destino.
  * **ACTUALIZAR**: los datos del webhook se envían en el **cuerpo** a **actualizar un recurso existente** en el sistema de destino.
  * **PARCHE**: los datos del webhook se envían en **cuerpo** a **actualización parcial** un recurso existente, modificando únicamente los campos especificados.
  * **PUT**: los datos del webhook se envían en **cuerpo** a **reemplazar un recurso existente** completamente en el sistema de destino.
{% hint style="warning" %}* Guardar el cuerpo de la respuesta**Almacena la respuesta devuelta por el sistema de destino después de la llamada al webhook.

**
{% endhint %}Advertencia**: Almacenar respuestas grandes puede afectar el rendimiento de GLPI y el tamaño de la base de datos.
**

* **Ver el historial del artículo**: registra la ejecución del webhook y su respuesta en el historial del elemento de GLPI que lo desencadenó.

### Filtros

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/FOcsTQ68sOJ1mXJ1SYeo/webhook_filter.png" alt=""><figcaption><p>Filtro de destino de webhook</p></figcaption></figure>

Por defecto, se activa un webhook para **todo** objetos del tipo de artículo seleccionado. Los filtros permiten restringir el alcance, por ejemplo, solo a los tickets críticos o a las computadoras de una marca específica.

Los filtros se configuran utilizando la interfaz estándar de búsqueda de GLPI. Se pueden definir y guardar criterios para su reutilización, y **Vista previa** La función permite mostrar los resultados potenciales que coinciden con el filtro antes de aplicarlo al webhook.

### Seguridad

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/LVuVm1gPHDrSrB8fpgmy/webhook_security.png" alt=""><figcaption><p>Configurar la seguridad del webhook</p></figcaption></figure>

#### **Clave secreta**

El **Secreto** es una clave compartida entre GLPI y el sistema de destino (transmitida en un encabezado), que se utiliza para firmar las solicitudes de webhook enviadas por GLPI.

Este secreto es crucial para **autenticación**, ya que permite al servidor de destino verificar que la solicitud proviene realmente de GLPI y no de un tercero.

También garantiza **integridad** al permitir que el servidor de destino recalcule y compare una firma (sha256) generada a partir del contenido de la solicitud, utilizando el mismo secreto; si las firmas coinciden, la solicitud se confirma como auténtica e inalterada.

Además, el secreto mejora **seguridad** evitando que los atacantes falsifiquen solicitudes válidas o manipulen los datos durante la transmisión.

#### Retraso en la fecha de vencimiento

El **Retraso en la fecha de vencimiento** define una ventana de tiempo específica (por ejemplo, 10 horas) durante la cual una solicitud de webhook sigue siendo válida.

Esta configuración es esencial para **previniendo ataques de repetición**, ya que garantiza que, incluso si un actor malicioso intercepta una solicitud legítima, no podrá reutilizarla una vez que haya expirado el retraso.

Además, establece una validez temporal, garantizando que solo se procesen las solicitudes recientes y relevantes, lo que minimiza el riesgo de que el sistema objetivo acepte solicitudes obsoletas o fraudulentas.

#### **Desafío CRA**

El **CRA (Autenticación basada en desafío y respuesta)** es un mecanismo de seguridad en el que el sistema objetivo emite un "desafío"—típicamente una cadena o token aleatorio—a GLPI, lo que obliga a GLPI a generar y devolver una respuesta válida, a menudo utilizando un secreto compartido o una clave privada.

Este proceso es fundamental porque verifica la identidad del servidor de GLPI, asegurando que solo un servidor autorizado con las credenciales correctas pueda responder con éxito al desafío.

CRA es particularmente valioso en entornos de alta seguridad, donde confirmar que el servidor objetivo se está comunicando exclusivamente con la instancia auténtica de GLPI es esencial para mantener la confianza y prevenir el acceso no autorizado.

#### Autenticación OAuth

**OAuth** es un estándar de autorización abierto que permite a GLPI obtener de forma segura un token de acceso de un servidor de autorización dedicado, que luego se incluye en las solicitudes de webhook para autenticar su identidad.

Para utilizar **OAuth**, GLPI requiere tres elementos clave:

* el **URL** del punto final del token del servidor OAuth;
* a **ID del cliente** (un identificador público registrado en el servidor OAuth);
* y un **Secreto del cliente** (una clave confidencial que solo se comparte entre GLPI y el servidor OAuth).

#### Resumen de las opciones de seguridad para webhooks

| **Opción**           | **Propósito**                                                             | **Beneficio de seguridad**                                                 |
| -------------------- | ----------------------------------------------------------------------- | -------------------------------------------------------------------- |
| Secreto               | Clave compartida para firmar y validar las solicitudes de webhook.                       | Previene la falsificación y la manipulación.                                      |
| Retraso en la fecha de vencimiento     | Rango de tiempo para la validez de la solicitud.                                       | Previene los ataques de repetición.                                             |
| Desafío CRA        | Mecanismo de desafío-respuesta para autenticar GLPI con el sistema de destino. | Garantiza que solo los servidores autorizados puedan responder.                         |
| Autenticación OAuth | Utiliza tokens OAuth para autenticar GLPI con el sistema de destino.          | Autenticación segura basada en tokens con control de permisos detallado. |

### Editor de carga útil

El **carga útil** Un webhook de GLPI se refiere a los datos estructurados enviados como parte de una solicitud (típicamente en formato JSON) al sistema de destino.

Este payload contiene los detalles esenciales relacionados con un evento específico, lo que permite que el sistema receptor procese o responda al evento en consecuencia.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/CEcTao6x72htZrmSjtBa/webhook_payload_editor.png" alt=""><figcaption><p>Utilizar el payload predeterminado</p></figcaption></figure>

Cuando se crea un webhook en GLPI, **cargamento predeterminado** se muestra y se utiliza automáticamente.

Este payload incluye información básica sobre el elemento que activó el webhook, así como detalles sobre el evento en sí.

Para **personalizar completamente** la carga útil—como agregar campos específicos, reorganizar los datos o incluir información adicional— **deshabilitar la opción "Usar el payload predeterminado"** y defina su propio formato de carga útil.

Recargar la página después de borrar el editor y guardar **devuelve la carga útil a su estado predeterminado** en modo de edición.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/6sQhQySedqJjImOgl58U/webhook_payload_details.png" alt=""><figcaption><p>Carga personalizada</p></figcaption></figure>

Al personalizar el payload del webhook, el `{{`editor de carga** incluye **función de autocompletado** que se activa tan pronto como escribes **.

Esta función le ayuda a insertar rápidamente variables dinámicas relacionadas con el elemento que desencadena el evento, como `{{item.id}}`, `{{item.name}}`, o `{{item.status.name}}`, etc.

Estas variables son {% hint style="info" %}reemplazado automáticamente** con los valores reales del elemento que activó el webhook, como un ticket, activo o usuario, asegurando que la carga útil enviada a los sistemas externos siempre sea precisa y relevante.

**
GLPI no impone un formato específico para los datos; es compatible con {% endhint %}texto plano, HTML, XML, JSON**, o cualquier otro formato personalizado.
**

#### Ejemplo de un Payload de Webhook para Mattermost

Al configurar un webhook en GLPI para enviar notificaciones a Mattermost, puede personalizar el payload para que coincida con el formato esperado por Mattermost. Aquí hay un ejemplo de cómo podría verse el payload:

```
{
  "text": "🚨 New critical ticket!",
  "attachments": [
    {
      "color": "danger",
      "title": "Ticket #{{ item.id }}",
      "text": "{{ item.name }}",
      "fields": [
        {
          "title": "Category",
          "value": "{{ item.category.name }}",
          "short": true
        },
        {
          "title": "Entity",
          "value": "{{ item.entity.completename }}",
          "short": true
        }
      ]
    }
  ]
}
```

Cuando este mensaje se envía a Mattermost, se mostrará como una tarjeta de mensaje enriquecida, similar a la siguiente:

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/SueQ0UWZsmFexi2L3qQu/example_nofig_mattermost.png" alt=""><figcaption><p>Ejemplo de notificación de Mattermost en formato de texto enriquecido</p></figcaption></figure>

### Encabezados personalizados

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/QhRueck6thzJdig6mlta/wehbook_custom_hearder.png" alt=""><figcaption><p>Añadir encabezados personalizados</p></figcaption></figure>

Esta sección de configuración permite a los usuarios definir **encabezados HTTP personalizados** que se incluirán en **Solicitud de webhook de salida** enviado al sistema de destino.

Los encabezados personalizados pueden tener varios propósitos clave:

`Authorization``API-Key`Autenticación y autorización* : Encabezados como **, **, o se pueden agregar tokens personalizados para autenticar la solicitud del webhook con el sistema de destino;
`Content-Type: application/json``Content-Type: application/xml`Especificación de tipo de contenido* : Puede definir explícitamente el formato del payload (por ejemplo, **, **) para asegurar que el sistema de destino interprete correctamente los datos;
* **Metadatos y contexto**: Los encabezados personalizados pueden incluir metadatos adicionales, como identificadores de solicitud, marcas de tiempo o detalles específicos del entorno, que ayudan al sistema de destino a procesar o enrutar la solicitud de manera adecuada.
{% hint style="success" %}* Compatibilidad con APIs**: Muchas APIs de terceros requieren encabezados específicos para funcionar correctamente. Los encabezados personalizados permiten que los webhooks de GLPI cumplan con estos requisitos sin problemas.

**
La función de autocompletado, que se activa tan pronto como empiezas a escribir `{{`, también está disponible para encabezados personalizados.
{% endhint %}

### Registros de consultas

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/VgGRXiGXjxw8dUaa9IF3/webhook_queries_logs.png" alt=""><figcaption><p>Ver en el registro de consultas</p></figcaption></figure>

El **Registros de consultas** tab muestra todos los webhooks relacionados con el actual: los que ya se han enviado, los que están pendientes de enviarse, etc.
Funciona de la misma manera que el **Webhooks en cola** ver, pero es específico para el webhook seleccionado.
Cada entrada muestra **código de estado**, y puede utilizar **Enviar forzosamente** botón para activar manualmente la entrega de un webhook pendiente.
También puede hacer clic en el ID de una entrada de registro de consulta para ver su información detallada.

### Vista previa

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8vpQbqmIMCYrvoXaEjhs/webhook_preview.png" alt=""><figcaption><p>Vista previa del webhook</p></figcaption></figure>

El **Vista previa** la opción permite a usted (1) seleccionar un elemento disponible en GLPI (solo los elementos que coincidan con la configuración) *tipo* La lista de los elementos del webhook se encuentra en la siguiente sección.
Muestra tanto el (2) **Datos de la API de GLPI** (la fuente de datos interna utilizada por el webhook) y el (3) **datos de carga** que se enviará al sistema externo.

`glpi_queuedwebhooks`Pendiente
Wehbooks

Cuando ocurre un evento, GLPI no envía el webhook inmediatamente. En cambio, se coloca en un ## cola** (**). Este enfoque evita que la interfaz de usuario se ralentice.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/H3nAnVCtbzWLgyx4Kdyu/queue_notif_webhook.png" alt=""><figcaption><p>Acciones automáticas para Webhook</p></figcaption></figure>

Un `queuedwebhook`Acción automática** (**) procesa automáticamente la cola:

* Recupera webhooks pendientes
* Envía solicitudes HTTP
* Maneja errores y vuelve a intentarlo
* Actualizar los estados de las URL web

Puede ver la cola en **Administración > Configuración > Webhooks > Cola de webhooks**:

* Ver webhooks pendientes
* Forzar manualmente el envío
* Verificar los códigos de estado de la respuesta
* Reenviar webhooks fallidos

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/CPtENdhZLBMYuJ3ysf34/view_webhook_queue.png" alt=""><figcaption><p>Cola de webhooks</p></figcaption></figure>

Otro `queuedwebhookclean`Acción automática** (**) limpia automáticamente la cola:

* Elimina los webhooks enviados correctamente antiguos (después de X días)
* Elimina los webhooks que han alcanzado el número máximo de intentos de reintento.