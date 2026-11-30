> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tabs/approvals.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Aprobaciones

Las solicitudes de aprobación permiten que un ticket o un cambio sean validados por una persona, un grupo o varias personas dentro del mismo grupo.

## Plantilla

Para simplificar el proceso de solicitud de aprobación, puede utilizar una plantilla.

### Crear una plantilla

* Vaya a **`Configuration`** > **`Dropdowns`** > **`Approval Template`**
* Haga clic en **`+ Add`**
* Llene los campos obligatorios
    * En **`Approver`**, puede seleccionar un usuario, un grupo o usuarios específicos de un grupo en particular
* Puede agregar una traducción si es necesario
* En el contenido, use variables para personalizar su plantilla (haga clic en **`Available Variables`** para ver la lista de variables)
* Guarde su plantilla

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ddfFplZjWXVFnUFGILMM/create-template_approval.png" alt=""><figcaption><p>Agregar una plantilla de aprobación</p></figcaption></figure>

***

## Paso de aprobación

El concepto de un paso de aprobación puede ser importante, especialmente si la solicitud de aprobación se envía a varios destinatarios.

Le permite especificar un porcentaje en el que la aprobación debe ser aceptada para que sea aprobada. Por ejemplo, si la solicitud se envía a dos personas y el paso de aprobación se establece en el 50 %, si una de las dos personas responde positivamente, la aprobación será aprobada. Por el contrario, si ambas responden negativamente, la aprobación será rechazada.

!!! warning
    Validación multinivel\
    Ejemplo: Si el porcentaje se establece en el 50 % y dos usuarios necesitan validar la solicitud, tan pronto como uno de ellos valide, la solicitud pasará al siguiente usuario o grupo. Si se requiere la validación de todos los miembros, ingrese 100 % en el Porcentaje mínimo de aprobación requerido.

    [Ver Validación multinivel](#multi-level-approval)

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/5uumUPIStKRV83UL70f5/Approval-setup.png" alt=""><figcaption></figcaption></figure>

Puede definir diferentes pasos de aprobación en **`Configuration`** > **`Dropdowns`** > **`Approval Step`**

* Haga clic en **`+ Add`**
* **Nombre** su paso de aprobación
* Agregue un **comentario** si es necesario
* Indica si debe ser **usado por defecto**
* Agrega el **porcentaje mínimo de aprobación requerido**
* Haz clic en **`+ Add`** para guardarlo

!!! danger
    Tenga en cuenta que si se envían múltiples aprobaciones por separado, se tendrá en cuenta el porcentaje de cada paso de cada aprobación para el cálculo final.

***

### Envía tu aprobación

* Para enviar una aprobación, abre el ticket que requiere aprobación.
* Haz clic en la acción **`Request approval`**

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/5dJychvWt9bPq5NBYS3l/add_approval.png" alt="" width="464"><figcaption><p>Ver aprobación</p></figcaption></figure></div>

* También puede ir a la pestaña **`Approvals`** desde el ticket y seleccionar su plantilla o ingresar manualmente la información que necesita:

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/l8oLtyUH8Hy4G5x5EmkE/send_approval.png" alt=""><figcaption></figcaption></figure>

* [*Paso de aprobación*](#approval-step)
* *Solicitante* (por defecto, la persona que usa la aprobación)
* *Aprobador* (usuario, grupo o usuarios del grupo)
* *Comentario*
* *Agregar un documento*
* Haga clic en **`+ Add`**

### Enviar una solicitud de aprobación

* Haga clic en **`Send a approval request`**
* Puedes usar [**`Template`** ](#creer-un-modele)para enviar una solicitud de aprobación
* En **`Approver`**, selecciona el tipo (usuario, grupo, usuarios de grupo)
* Selecciona el **usuario** o **grupo** requerido

!!! tip
    Si deseas agregar usuarios específicos a un grupo, selecciona **Usuario(s) de grupo** y luego selecciona los usuarios deseados.

    <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ytfoYWaz2VYAhHEEn2Xr/approvals-group-users.png" alt="add a new group for approval" data-size="original">

* Ingresa un **comentario**
* Puedes agregar un **documento** si es necesario
* Haz clic en **`+ Add`**

![Send a new approval request](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/KaXoo7CyITSNGXX0TwBg/approvals-send-request.png)

!!! info
    No puedes seleccionar varios grupos o usuarios a la vez; debes realizar solicitudes de aprobación independientes para cada grupo o usuario.

!!! tip
    Puedes agregar un grupo nuevo si es necesario. Haz clic en **+** en **Aprobador**. Consulta [Grupos](https://help.glpi-project.org/glpi-12/administration/groups.md) para obtener más información.

    <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8u33wUG6bt5Tfa077iER/approvals-add-group.png" alt="add a new group for approval" data-size="original">

***

## Estados

Hay 3 estados diferentes:

* Pendiente de aprobación
* Rechazado
* Otorgado

![Pending approval status](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8qoSwfKUBAKhC8fplYMd/approvals-waiting.png)

![Approval  status refused](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/gAsBYm1n5va30KStlgFG/approvals-refused.png)

![Approval status granted](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/0pwPziXpjOqi1cJNNQ3w/approvals-granted.png)

Las aprobaciones también se pueden ver en una lista en la misma ubicación.

![Approval statuses](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Hl7e2hbbIARIQ43kV2IZ/approvals-states.png)

Los usuarios pueden cambiar su estado de aprobación, ya haya sido concedido o rechazado previamente. Esto se puede hacer directamente desde el ticket o el Cambio.

<details>

<summary>Cómo cambiar el estado</summary>

![Change your status](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/RzoMLE8S6oK3efSqR8HJ/approvals-change-state.gif)

</details>

También es posible eliminar una aprobación. Sin embargo, tenga en cuenta que esto no cambia el estado final, por lo que deberá enviar una o más solicitudes de aprobación nuevas para obtener un resultado final.

![Change your status](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/pjndNhSipWCeeeMHgP4W/approvals-delete-approval.png)

***

## Responder a una aprobación

Cuando se solicita una aprobación, los destinatarios recibirán un correo electrónico (siempre que su dirección de correo electrónico esté ingresada en su [perfil](https://help.glpi-project.org/glpi-12/administration/profiles/profiles.md) de usuario).

Luego, es posible confirmar una aprobación ya sea por correo electrónico o a través del ticket correspondiente.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-0be3dcb1f02f8bc17b0b590304b1c655b362efd3%2Fimage%20(5)%20(1).png?alt=media" alt=""><figcaption><p>Responder a una solicitud de aprobación</p></figcaption></figure>

!!! info
    Si uno o más destinatarios no tienen una dirección de correo electrónico, un mensaje de error se lo informará. En ese caso, la aprobación deberá realizarse directamente desde el ticket.

    <img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-49820b5fb44051f3edbec31e1877c45ce2a13040%2Fimage%20(7)%20(2).png?alt=media" alt="" data-size="original">

***

## Ver resultados

Puedes consultar el progreso de aprobación en esta pestaña.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-1fdd83514ef7804e8d4eab206b3805726234fc99%2Fimage%20(6)%20(2).png?alt=media" alt=""><figcaption><p>progreso de aprobación</p></figcaption></figure>

***

## Aprobación multinivel

La aprobación multinivel permite que una solicitud de aprobación se envíe a varios destinatarios en secuencia. Por ejemplo, una solicitud debe ser aprobada por varios departamentos, pero debe seguir un proceso claro. El departamento administrativo envía una solicitud sobre la llegada de un nuevo empleado y reenvía el ticket al departamento de recursos humanos:

1. El departamento de recursos humanos aprueba los detalles relativos al nuevo empleado y luego aprueba el ticket, el cual se envía al departamento de contabilidad.
2. El departamento de contabilidad crea un perfil de usuario en su software de nómina y luego aprueba el ticket, el cual se envía al departamento de TI.
3. El departamento de TI aprueba el equipo para el nuevo empleado y luego aprueba el ticket, el cual se envía al jefe de departamento.
4. El jefe de departamento cierra el ticket una vez que se han aprobado los pasos anteriores.

### Pasos de aprobación

Configurar los pasos de aprobación es fundamental para que este proceso funcione. Cada grupo o usuario requerido para aprobar una solicitud debe tener su propio paso de aprobación. Tomemos el ejemplo mencionado anteriormente:

1. Recursos Humanos
2. Contabilidad
3. TI
4. Jefe de departamento

Por lo tanto, debes configurar tus pasos de validación para que cada departamento (o grupo, usuario, etc.) tenga su propio paso de validación, que luego se utilizará para configurar las reglas de negocio para los tickets (consulta el capítulo anterior para crear un paso de validación):

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/bHu0DefuToo4xqbNsK29/approval-multi-level-view.png" alt=""><figcaption><p>Ejemplo de pasos de validación multinivel</p></figcaption></figure>

Cada paso debe tener configurado un umbral mínimo. Si este valor no es 100, tenga en cuenta que la validación puede enviarse al siguiente nivel incluso si no todos los miembros han validado la solicitud.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/1DU1tE9xk7UtOhFZ9otN/approval-multi-level-detail.png" alt=""><figcaption><p>Detalles del paso de validación</p></figcaption></figure>

### Reglas de negocio para Tickets

Gracias a los pasos de validación, ahora es posible implementar reglas que secuencien el envío de validaciones.

En nuestro ejemplo, la primera regla que desencadena el envío de validaciones se basará en la categoría. El diagrama a continuación representa la ruta del Ticket hasta su cierre.

```
🟢 TRIGGER: New ticket (Category: "Newcomer")
│
▼
🟦 LEVEL 1: Human Resources (HR Group)
│
├─ ❌ Rejected ────────── 🛑 FULL CANCELLATION
│
├─ ✅ Accepted
▼
🟦 LEVEL 2: Accounting (Accounting Group)
│
├─ ❌ Rejected ────────── 🛑 FULL CANCELLATION
│
├─ ✅ Accepted
▼
🟦 LEVEL 3: IT (IT Group)
│
├─ ❌ Rejected ────────── 🛑 OVERALL CANCELLATION
│
├─ ✅ Accepted
▼
🟦 LEVEL 4: Head of department (Director Group)
▼
🏁 SUCCESS: The ticket can be closed
```


#### Regla de categoría

* Desde **`Administration`** > **`Rules`** > **`Business Rules for Tickets`**
* Agregue una nueva regla mediante **`+ Add`**
* Ingrese un título claro para que pueda encontrarlo fácilmente más adelante
* Deje el operador lógico como **AND**
* En **`Rule used for`**, ingrese **`Add`**
* Recuerde **`activate`** su regla

**Criterios**:

<table data-header-hidden="false" data-header-sticky><thead><tr><th>CRITERIO</th><th>CONDICIÓN</th><th>RAZÓN</th></tr></thead><tbody><tr><td>Categoría</td><td>es</td><td>Nuevo ingreso</td></tr></tbody></table>

**Acciones**:

<table data-header-hidden="false" data-header-sticky><thead><tr><th>CAMPOS</th><th>TIPO DE ACCIÓN</th><th>VALOR</th></tr></thead><tbody><tr><td>Establecer paso de solicitud de aprobación</td><td>Enviar</td><td>Aprobación de ingresante Nivel 1 (RH)</td></tr><tr><td>Enviar una solicitud de aprobación - Grupo</td><td>Enviar</td><td>Recursos humanos</td></tr></tbody></table>

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/dP7vp3YArr8Aqsmsmd1Q/approval-multi-level-rule-level1.png" alt=""><figcaption><p>Regla de validación de Nivel 1</p></figcaption></figure>

#### Regla posterior a la aprobación del departamento anterior

**Criterio**:

* Agregue una nueva regla como antes, luego especifique el criterio y las acciones necesarias. Para esta sección, indicaremos que si el departamento anterior ha aprobado la solicitud, se debe enviar al siguiente departamento en el proceso de aprobación:

<table data-header-hidden="false" data-header-sticky><thead><tr><th>CRITERIO</th><th>CONDICIÓN</th><th>RAZÓN</th></tr></thead><tbody><tr><td>Paso de aprobación</td><td>es</td><td>Aprobación de nuevo ingreso Nivel 1 (RH)</td></tr><tr><td>La aprobación</td><td>es</td><td>Concedida</td></tr></tbody></table>

**Acciones**:

<table data-header-hidden="false" data-header-sticky><thead><tr><th>CAMPOS</th><th>TIPO DE ACCIÓN</th><th>VALOR</th></tr></thead><tbody><tr><td>Establecer paso de solicitud de aprobación</td><td>Enviar</td><td>Aprobación de nuevo empleado Nivel 2 (Contabilidad)</td></tr><tr><td>Enviar una solicitud de aprobación - Grupo</td><td>Enviar</td><td>Contabilidad</td></tr></tbody></table>

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/eJNy5yXcpHhzi0hQWVTJ/approval-multi-level-rule-level2.png" alt=""><figcaption><p>Règle approbation niveau 2</p></figcaption></figure>

Este paso debe repetirse hasta el último aprobador para completar todo el proceso. Debe obtener un resultado similar a este:

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FCWf0lj2cc5MXkh61qOsX%2Fapproval-multi-level-set.png?alt=media&amp;token=94339869-2ac3-4061-b2c3-f6fad77181f6" alt=""><figcaption><p>Conjunto de reglas de validación</p></figcaption></figure>

{% hint style="success" icon="bullhorn" %}
**Las reglas deben ejecutarse en orden inverso** (consulte la captura de pantalla anterior: el nivel de validación más alto en la parte superior, luego el primer nivel de validación en la parte inferior). Esto garantiza que se compruebe cada regla para enviar la solicitud de validación al destinatario correcto y evita enviarla simultáneamente a todos los destinatarios.
{% endhint %}

#### Regla de rechazo

Si uno de los miembros rechaza la solicitud, se debe tomar una acción para detener el proceso. Aquí cerraremos el ticket, pero puede agregar otra acción según sea necesario.

**Criterios**:

<table data-header-hidden="false" data-header-sticky><thead><tr><th>CRITERIO</th><th>CONDICIÓN</th><th>MOTIVO</th></tr></thead><tbody><tr><td>Paso de aprobación</td><td>contenga</td><td>Recién llegado</td></tr><tr><td>Aprobación</td><td>es</td><td>Rechazado</td></tr></tbody></table>

**Acciones**:

<table data-header-hidden="false" data-header-sticky><thead><tr><th>CAMPOS</th><th>TIPO DE ACCIÓN</th><th>VALOR</th></tr></thead><tbody><tr><td>Estado</td><td>Asignar</td><td>Resuelto</td></tr></tbody></table>

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/jGYJvFfkhJb2ZrKIpKMb/approval-multi-level-rule-cancel.png" alt=""><figcaption><p>Regla de rechazo</p></figcaption></figure>

### Aprobadores

Se puede usar una regla para enviar una solicitud de aprobación a las siguientes partes:

* Usuario
* Supervisor del solicitante
* Usuarios del grupo
* Grupo
* Supervisor del grupo del solicitante
* Supervisor del grupo de técnicos


---