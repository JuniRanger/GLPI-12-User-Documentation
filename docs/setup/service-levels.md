[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/service-levels.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Niveles de servicio

## Entendiendo los niveles de servicio

La gestión de niveles de servicio es uno de los pilares de un servicio de soporte técnico. En GLPI, esta gestión se basa en dos mecanismos complementarios: **Nivel de servicio** (Acuerdo de Nivel de Servicio) y **OLA** (Acuerdo de Nivel Operacional). Permiten garantizar los tiempos de procesamiento de tickets, activar acciones automáticas y notificar a las personas adecuadas antes de que se incumpla un plazo.

***

## SLA y OLA

GLPI distingue entre dos tipos de acuerdos de nivel de servicio: SLA, que es el acuerdo entre un proveedor de TI y su cliente, y OLA, que es el acuerdo entre grupos o departamentos internos del mismo proveedor:

* El **Nivel de servicio** formaliza el compromiso realizado con el cliente final (usuario, entidad, empresa que se beneficia del soporte, etc.). Es un acuerdo documentado entre un proveedor de servicios de TI y un cliente, que define los servicios requeridos y el nivel de servicio esperado. GLPI permite registrar estos SLAs para que el servicio proporcionado siga siendo conforme al contrato firmado entre las dos partes.
{% hint style="success" icon="trophy" %}El * OLA** es un servicio de nivel de IT puramente interno: se utiliza, por ejemplo, para definir el plazo en el que un equipo de soporte debe transferir un Ticket a otro equipo, sin que este compromiso sea visible o exigible para el cliente.

**
El SLA protege la relación con el cliente; el OLA organiza los mecanismos internos que permiten cumplir con esta promesa.
{% endhint %}

***

## Seguimiento

Estos dos tipos de acuerdos se utilizan en GLPI para realizar un seguimiento opcional de dos plazos:

* el tiempo máximo que debe transcurrir antes de que se asigne un ticket a un técnico
* el tiempo máximo que debería transcurrir antes de que se resuelva un ticket.

Estos dos plazos corresponden a indicadores bien conocidos en la gestión de servicios:

* **TTO – Tiempo para adquirir**: el tiempo máximo para asumir la responsabilidad del ticket.
* **TTR – Tiempo de resolución**: el tiempo máximo para resolver el ticket.

Un SLA o un OLA pueden cubrir uno, el otro o ambos indicadores simultáneamente, dependiendo de lo que establezca el contrato o la organización interna.

***

## Calendario

El cálculo de plazos depende de un calendario.

Un calendario puede asociarse con un SLA o un OLA. Por defecto, si no se asocia ningún calendario, los cálculos se realizan en base a un horario de trabajo continuo, 7 días a la semana, las 24 horas del día. También es posible utilizar el calendario asociado al ticket, es decir, el calendario de la entidad a la que está asociado el ticket.

El método de cálculo cambia según la unidad elegida para el tiempo de resolución:

* Si el tiempo máximo de resolución se expresa en días, todos los cálculos se realizan en días (D+1, D+4, etc.), teniendo en cuenta el calendario para determinar los días hábiles; con el indicador "Fin del día laboral", el plazo correspondiente se refiere al final del día laboral correspondiente.
* Si el tiempo máximo de resolución se expresa en horas o minutos, los cálculos tienen en cuenta las horas de apertura definidas en el calendario: por ejemplo, para un SLA de H+4 con horarios de apertura de 8:00 a.m. a 6:00 p.m., un ticket abierto a las 4:00 p.m. tendrá una fecha límite fijada para las 10:00 a.m. del día siguiente.

**Punto importante**: colocar un ticket en " **pendiente** "El estado "en espera" pone el SLA en modo de espera; por ejemplo, si el ticket permanece en espera durante 3 horas, la fecha límite se pospone automáticamente en 3 horas. Esto evita que un ticket bloqueado por el cliente (esperando información, piezas, validación) penalice injustamente al técnico o al proveedor.

Por eso, el primer paso en cualquier configuración seria es definir los calendarios de referencia (horario laboral, disponibilidad, festivos, etc.) antes de crear siquiera los SLAs o OLAs.

***

## Creando un SLA

La creación de un SLA se realiza desde `Configuration``Service Levels`** > ******.

{% stepper %}
{% step %}

### **Crear el registro del SLA**

`+ Add`Haga clic en * ****
* Proporcione al SLA una definición explícita **nombre** (por ejemplo, "Soporte estándar – 5 días").
{% hint style="warning" icon="calendar-days" %}Seleccione * calendario** para seleccionar desde la lista desplegable, o crear una nueva si ninguna es adecuada.

**
Este paso del calendario es crucial: determina las franjas de tiempo de apertura o intervención que se tienen en cuenta en todos los cálculos de plazos.
{% endhint %}

`+ Add`Haga clic en * ****

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-7dfd28b5d2de79a647cee5be090fd883016bbd3e%2Fsla-add.png?alt=media" alt=""><figcaption><p>Añadir un nuevo SLA</p></figcaption></figure>
{% endstep %}

{% step %}

### Agregar un valor de "Tiempo de propiedad" (TTO)

En el registro del SLA:

`Add a new item`Haz clic en * ****.
* Seleccionar **TTO** bajo **Es hora de tomar posesión**.
* Introduzca el valor esperado, que generalmente se establece en el contrato (por ejemplo, 4 horas).
* También, introduzca la frecuencia.
`+ Add`Validar con * ****.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-b93cf0e08ea92c0e145d75d177791c24e7eb20d1%2Fsla-add-tto.png?alt=media" alt=""><figcaption><p>Añadir un TTO</p></figcaption></figure>
{% endstep %}

{% step %}

### Agregar un tiempo de resolución (TTR)

`Add a new item`Haga clic nuevamente en * ****.
* Seleccionar **Tiempo para resolver**.
* Introduzca el valor deseado (por ejemplo, 5 días).
* Indique si el último día del plazo debe ser un día hábil.
`+ Add`Validar con * ****.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-bf22d3b4ef712bada76d7fc1b860389cc94c954b%2Fsla-add-ttr.png?alt=media" alt=""><figcaption><p>Añadir un TTR</p></figcaption></figure>

Al final de estos dos pasos, el compromiso es claro y fácil de entender: un ticket asociado a este SLA debe ser asignado dentro de las 4 horas y resuelto dentro de los 5 días hábiles.
{% endstep %}

{% step %}

### Crear un OLA

Crear un OLA sigue un procedimiento idéntico al de un SLA:

* nombre,
* calendario
* a continuación, se puede añadir opcionalmente un TTO y/o un TTR.

La única diferencia es conceptual: la OLA formaliza un compromiso interno (entre niveles de soporte, entre equipos) en lugar de un compromiso contractual con el cliente.

Nota, **una evolución significativa introducida por GLPI 12**: ahora se pueden asignar múltiples OLAs al mismo ticket. Esto permite, por ejemplo, modelar el soporte en varios niveles: si el nivel 1 de soporte no resuelve un ticket dentro de las 48 horas, se remite al nivel 2, que a su vez tiene su propio tiempo de procesamiento interno, todo sin afectar al SLA contractual con el cliente.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-165cf203270ad68a37bc3f0fe07161cb6b569304%2Fsla-multiple-ola.png?alt=media" alt=""><figcaption></figcaption></figure>
{% endstep %}

{% step %}

### Asignar automáticamente los SLA/OLA a los tickets

Para evitar la entrada manual de un SLA para cada ticket, GLPI permite automatizar esta asignación a través de **motor de reglas de negocio para tickets** (reglas de negocio para el tipo de ticket).

**El principio**: define criterios (categoría, entidad, prioridad, tipo de solicitud, etc.) y, cuando un ticket cumple con estos criterios, la regla asigna automáticamente el SLA y/o OLA correspondiente. Por lo tanto, es posible tener múltiples niveles de servicio coexistiendo: uno para una categoría de ticket específica y otro para el resto.

**Dos puntos de precaución**:

* Si un SLA o OLA se asigna manualmente al abrir un ticket (por el usuario o a través de una plantilla de ticket), las reglas de negocio no pueden redefinirlo posteriormente.
* Tan pronto como se asigna un SLA/OLA a un ticket, se reproduce completamente, lo que desencadena la ejecución de las acciones asociadas con sus niveles de escalamiento.

**Ejemplo de una regla de asignación de SLA**:

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-7a735e629d4ee5a213cb419f4e6d8ddc8430302c%2Fsla-rules.png?alt=media" alt=""><figcaption><p>Ejemplo de asignación de SLA</p></figcaption></figure>
{% endstep %}
{% endstepper %}

***

{% stepper %}Niveles de escalamiento

Un SLA o OLA sin un nivel de escalamiento simplemente establece un plazo teórico. ## niveles de escalada** que transformen este plazo en acciones concretas.

Cada nivel de escalamiento desencadena acciones automáticas diseñadas para resolver el ticket lo más rápido posible. Esto ocurre antes o después de la fecha de vencimiento del SLA/OLA, dependiendo del plazo definido: por ejemplo, un día antes del plazo, el ticket puede ser reasignado al nivel de soporte 2 y su prioridad se establece en "Alta".

Estos niveles pueden estar condicionados por criterios: sin criterios, el nivel se activa sistemáticamente; con criterios, estos se verifican antes de su aplicación (por ejemplo, enviar un recordatorio al administrador solo si el ticket aún está en estado "Nuevo").

**
{% step %}

### Configurar un nivel de escalamiento en un TTO

De `Configuration``Service Levels`** > ******, abra la pestaña SLA (o OLA) y haga clic en el TTO correspondiente:

* En **Nivel de escalada** pulsar la tecla Tab, introducir un nombre
* Indicar el tiempo de ejecución (antes, después o al finalizar el plazo TTO)
* Activar el nivel de escalamiento
`+ Add`Haga clic en * ****

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-ff6071cb5f156014be490e230b72452978c7a915%2Fsla-escalation-levels.png?alt=media" alt=""><figcaption><p>Adición de un nivel de escalamiento al SLA</p></figcaption></figure>

Se redirigirá a la configuración del nivel de escalamiento para definir la regla correspondiente:

* **Criterios** fila: por ejemplo, "Estado es Nuevo".
* **Acciones** fila: por ejemplo, asignar un grupo de técnicos, y luego cambiar la prioridad a "Muy alta".

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-d306fd2a274aab569c46c902c8966ea4cf91a6ad%2Fsla-climbing-level-rule.png?alt=media" alt=""><figcaption><p>Regla de nivel de escalada</p></figcaption></figure>

{% hint style="info" icon="vial" %}
Ejemplo: si el ticket aún está en " **Nuevo** " estado en el momento en que el equipo de TTO se acerca, un **grupo de técnicos** es automáticamente **asignado**, y **prioridad** se eleva a " **Muy alto** ."
{% endhint %}
{% endstep %}

{% step %}

### Configurar un nivel de escalamiento en un TTR

La lógica es idéntica, con una sutil diferencia: cuando desea cubrir todos los "tickets pendientes", generalmente necesita combinar dos criterios utilizando el operador lógico. {% hint style="info" icon="vial" %}O{% endhint %} en lugar de "Y", por ejemplo, "El estado no es 'Cerrado' O 'El estado no es 'Resuelto'". Una acción típica consiste entonces en activar el envío de recordatorios automáticos de SLA.

**
Ejemplo: dos días antes de la fecha límite de TTR, si el ticket no está cerrado ni resuelto, se envía automáticamente un recordatorio para indicar que se acerca la fecha límite de resolución.
**

Este mismo mecanismo de escalamiento se repite de forma idéntica para las OLA.
{% endstep %}
{% endstepper %}

***

`Ticket Recall`Configurar destinatarios para recordatorios

Los recordatorios se basan en ## **** notificación y su plantilla asociada. Por defecto, los destinatarios de esta notificación están vacíos; por lo tanto, es necesario configurarlos para que las personas correspondientes reciban las alertas de SLA.

Para ello:

`Configuration`Ir a `Notifications``Notifications`*  > ****** > ******
`Ticket Recall`Buscar el * **** notificación
* En **Destinatarios** seleccionar los objetivos deseados (perfil, grupo, grupo de tickets, solicitante, administrador de entidad, etc.)
* También es posible configurar la exclusión de destinatarios.
`Modify`Haga clic en * ****.

***

## Activar la acción automática y verificar la programación Cron

La acción automática denominada `slaticket``Configuration``Automatic Actions` debe ser activado desde ****** > ******: debe programarse, ejecutarse en modo CLI, con una frecuencia mínima de 5 minutos.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-466ad37f776562f888e0ed311271fd08f0ffd46c%2Fsla-automatic-actions.png?alt=media" alt=""><figcaption><p>Configuración automática de acciones para Slaticket</p></figcaption></figure>

Para instancias locales, también debe <a href="https://help.glpi-project.org/glpi-12/setup/crontasks.md#configure-cli-mode" class="button secondary">asegurar que la tarea cron del servidor esté correctamente configurada</a>, de lo contrario, las acciones automáticas no se ejecutarán, incluso si parecen estar configuradas correctamente en la interfaz.

**Ver la configuración de cron de GLPI**

***

## Resumen

Para implementar una gestión integral de los niveles de servicio en GLPI, el orden lógico es el siguiente:

1. **Calendarios**Definir los horarios (horario laboral, disponibilidad, festivos).
2. **Nivel de servicio**Crear niveles de servicio contractual (TTO / TTR) según el tipo de compromiso con el cliente.
3. **OLA**: crear niveles de servicio internos, posiblemente de forma en cascada (nivel 1 → nivel 2).
4. **Reglas de negocio**Automatizar la asignación de acuerdos de nivel de servicio (SLAs) / acuerdos de nivel de servicio (OLAs) en función de la categoría, la entidad, la prioridad, etc.
5. **Niveles de escalada**: programar acciones antes/después de la fecha límite (reasignación, cambio de prioridad, recordatorio).
6. **Notificaciones**: completar los destinatarios para el modelo "Recordatorio de Ticket".
`slaticket`7. Acción automática ****Verificar que esté programado en la línea de comandos, con un intervalo máximo de 5 minutos.
8. **Cron**Verificar que la tarea programada del servidor se está ejecutando correctamente (en instancias locales).

***


---