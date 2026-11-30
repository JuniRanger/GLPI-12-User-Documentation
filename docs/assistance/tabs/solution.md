> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tabs/solution.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Solución

La solución le permite cerrar un ticket. Una vez que se ha enviado la solución, el usuario recibe una notificación pidiéndole que apruebe o rechace la solución. Si la rechaza, el ticket permanecerá abierto. Si la acepta, el ticket permanecerá cerrado. Si el usuario no realiza ninguna acción, el ticket se marcará automáticamente como resuelto después de un período de tiempo definido por el administrador (15 días por defecto). Durante este tiempo, el usuario aún tiene la opción de reabrir el ticket. Después de este período, ya no será posible reabrirlo.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/z19bbemHuAk65RZ1iPPx/add_solution.png" alt=""><figcaption><p>Ver solución</p></figcaption></figure></div>

<table><thead><tr><th data-type="image">Icono</th><th>Explicación</th></tr></thead><tbody><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/UWhRoTNv4mr6Gzo9FbcL/search_in_knowledgebase.svg">search_in_knowledgebase.svg</a></td><td>Busque en la base de conocimiento para ver si existe una solución</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8w6X8VPJfVlUYFsFm7wF/followup_template.svg">followup_template.svg</a></td><td>Elija una plantilla de seguimiento</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/v7QnsJHm4czGBMCdDy0K/category.svg">category.svg</a></td><td>Elija o agregue un tipo de solución</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WY7YewyzuP2r1RBIqJmH/save_add_knowledgebase.svg">save_add_knowledgebase.svg</a></td><td>Guardar y agregar a la base de conocimiento</td></tr></tbody></table>


## Agregar una solución

* Para agregar una solución, haga clic en el botón con el mismo nombre;
* Agregue su comentario;
* Agregue un documento si es necesario;
* Haga clic en **`+ Add;`**

## Plantilla

Es posible crear una plantilla de solución para aumentar la velocidad y la eficiencia.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/0feLkamh64khS1ft7qvY/solution_template.png" alt=""><figcaption><p>Ver plantilla de solución</p></figcaption></figure>

Puede agregar una plantilla yendo a **`Dropdwons`** > **`Assistance`** > **`Solution templates`** o directamente mediante el formulario de solución en el ticket haciendo clic en **`+`** junto a ![](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8w6X8VPJfVlUYFsFm7wF/followup_template.svg)

* Agregue un **nombre** (que aparecerá en las listas desplegables);
* Agregue un **comentario** (opcional);
* Elija el [**tipo de solución**](#solution-type);
* Escribe tu **contenido** (puedes usar variables, haz clic en "Variables disponibles" para ver la lista);
* Haz clic en **`+ Add`**;
* Después de grabar, puedes agregar una traducción.

## Tipo de solución

Los tipos de solución se utilizan para describir cómo se ha resuelto un ticket. Proporcionan información e indican el tipo de acción que llevó al cierre del ticket.

Por ejemplo:

* Solución aplicada (incidente resuelto de hecho);
* Solución alternativa (solución temporal);
* Información proporcionada (explicación o procedimiento proporcionado);
* Corrección implementada (parche, actualización);
* Sin solución (ticket cerrado sin que sea posible ninguna acción).

Pueden ser útiles para estadísticas, por ejemplo.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/z90ZwFBd1t5r24P5AeKN/solution_type.png" alt=""><figcaption><p>Tipo de solución</p></figcaption></figure>

Puede agregar un tipo de solución yendo a **`Dropdwons`** > **`Assistance`** > **`Solution type`** o directamente mediante el formulario de solución en el ticket haciendo clic en **`+`** junto a ![](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/v7QnsJHm4czGBMCdDy0K/category.svg).

* Agregue un **Name** (que aparecerá en las listas desplegables);
* Agregar comentario (opcional);
* Debe definir quién podrá verlo y cómo:
  * Visible para un incidente (Sí/no)
  * Visible para un problema (Sí/no)
  * Visible para un cambio (Sí/no)
  * Visible para un solicitante (Sí/no)
* Haz clic en **`+ Add`**;
* Después de grabar, puedes agregar una traducción.

## Aprobación de solución

Las aprobaciones de solución permiten **validar** o **rechazar** la solución propuesta en un ticket.

La aprobación de solución es un paso opcional (el solicitante no está obligado a responder; el ticket se cerrará permanentemente después de cierto período de tiempo incluso si no hay respuesta) en el ciclo de vida del ticket que implica enviar la solución al solicitante para su confirmación antes de que el ticket se cierre oficialmente.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/bvzf8eeTfZBxKfcfTWr1/approval_solution.png" alt=""><figcaption><p>Aprobación de solución</p></figcaption></figure></div>

Si el solicitante aprueba o no responde a la aprobación, el ticket cambiará a estado cerrado después de un período determinado o se puede cerrar manualmente.

Si el solicitante rechaza la solución, el ticket permanecerá abierto hasta que se encuentre una solución.

### Especificidad

A partir de GLPI11, ahora es posible definir qué Perfiles tienen el derecho de **aprobar** o **rechazar** una solución, así como **responder a una encuesta de satisfacción** para los Ticket que hayan creado. Este derecho es aplicable para **interfaces estándar**.

Este nuevo derecho se llama: **Aprobar solución / Responder encuesta (mi ticket)**\
Está disponible en la configuración de derechos del perfil, **`Administration`** > **`Profiles`** > ***Mi\_Perfil*** > **`Tickets`** :

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ImCM9zcUm11EiqnJkTRw/authorization_approval_solution.png" alt=""><figcaption></figcaption></figure>

#### Ejemplo

En el ejemplo a continuación:

* El técnico de usuarios crea un ticket para el usuario Joe, a quien por lo tanto lista como el Solicitante,
* pero se asigna a sí mismo como el Técnico.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/BC5FxMDB0G8sthZKDzCc/open_ticket_by_another.png" alt=""><figcaption><p>Ticket abierto por un tercero</p></figcaption></figure>

Por lo tanto, el técnico es el creador y el técnico asignado, pero no el solicitante. En nuestra situación, queremos que no pueda aceptar soluciones y solicitudes de satisfacción.

Con el permiso **Aprobar solución/Responder encuesta (mi ticket)**, no podrán aprobar o rechazar la solución, ni responder a la encuesta de satisfacción asociada con el ticket que crearon.

### Cierre automático

Puede configurar un período durante el cual el solicitante puede reabrir su ticket. Después de este período, el ticket se cerrará de forma permanente (solo un superadministrador podrá reabrirlo).

Para administrar el período después del cual un ticket debe cambiar del estado **resuelto** al estado **cerrado**:

* Ir a **`Administration`** > **`Entity`** > ***Mi\_Entidad >*** **`Assistance`**;
* Seleccione el periodo para:
  * Cierre automático de tickets resueltos después de
  * Purga automática de tickets cerrados después de

!!! danger
    **Tenga en cuenta que purgar tickets cerrados eliminará los tickets con este estado.**

!!! tip
    El cierre automático de los ticket resueltos se gestiona mediante la acción automática "**`closeticket`**".

    La depuración de los ticket cerrados se gestiona mediante la acción automática "**`purgeticket`**".

    Revise sus acciones automáticas para activar la(s) opción(es) seleccionada(s) (**`Setup`** > **`Automatic actions`** o vaya a [acciones automáticas](https://help.glpi-project.org/glpi-12/setup/crontasks.md) para más detalles).


---