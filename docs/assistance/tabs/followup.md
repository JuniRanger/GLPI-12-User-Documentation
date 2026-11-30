> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tabs/followup.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Seguimiento

Los seguimientos permiten la comunicación entre los interesados del ticket. Si se han configurado [notificaciones](https://help.glpi-project.org/glpi-12/setup/notifications.md), se notifica a cada interesado cuando se realiza una actualización en el ticket.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/HDiuR72grVVWf3C0qoaT/add_followup.png" alt=""><figcaption><p>Ver seguimiento</p></figcaption></figure>

<table><thead><tr><th width="171" data-type="image">Icon</th><th>Explicación</th></tr></thead><tbody><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/UWhRoTNv4mr6Gzo9FbcL/search_in_knowledgebase.svg">search_in_knowledgebase.svg</a></td><td>Buscar en la base de conocimiento para ver si existe una solución</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8w6X8VPJfVlUYFsFm7wF/followup_template.svg">followup_template.svg</a></td><td>Elegir una plantilla de seguimiento</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/iTYDv1MKFiaxHPqlAl8V/followup_source.svg">followup_source.svg</a></td><td>Elegir la fuente de seguimiento (Directo, Correo electrónico, Formulario, Mesa de ayuda, Otro, Teléfono, Escrito)</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/XRbzx0XAWfBQ3S0UC1cP/private_followup.svg">private_followup.svg</a></td><td>Cambiar a <a data-footnote-ref href="#user-content-fn-1">público o </a>privado <strong><code>Configuración</code></strong> > <strong><code>General</code></strong> > <strong><code>Valores predeterminados</code></strong> > <strong><code>Asistencia</code></strong> si las tareas deben marcarse como privadas o públicas de forma predeterminada.</td></tr><tr><td><a href="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WY7YewyzuP2r1RBIqJmH/save_add_knowledgebase.svg">save_add_knowledgebase.svg</a></td><td>Guardar y agregar a la base de conocimiento</td></tr></tbody></table>


## Agregar un seguimiento

* Para agregar un seguimiento, haga clic en Responder;
* Agregue su comentario;
* Agregue un documento si es necesario;
* Puede agregar un motivo de pendiente <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/NH1BsBuzIRO33KsDB8ZU/active_pending_reason.png" alt="" data-size="line"> (consulte [motivo de pendiente](https://help.glpi-project.org/glpi-12/assistance/tabs/pending-reason.md));
* Haga clic en **`+ Add;`**

Una vez que se agrega el seguimiento, el ticket cambia al estado **pending**.

## Actualizar un seguimiento

Durante la actualización de un seguimiento, se le ofrecerán dos opciones:

* Editar;
* Promover a ticket.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lH57AVJPiX3mLjmvzykn/edit_followup.png" alt=""><figcaption><p>Editar seguimiento</p></figcaption></figure></div>

### Editar

* Para actualizar su seguimiento, haga clic en ![](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Yn6sSEeRqfaYaVgrQGHl/menu_edit.svg);
* Haga clic en **`Edit`** ;
* Actualice su comentario
* Haga clic en **`Save`**

!!! info
    Se puede enviar una notificación de "Seguimiento de actualización" si está habilitada. Vaya a **`Setup`** > **`Notifications`** > **`Notifications`**

### Promover a ticket

Puede suceder que un seguimiento conduzca a otra anomalía, a una actualización de la documentación que deba realizarse, etc. Luego, puede convertir un seguimiento en un ticket.

## Plantilla

Es posible crear una plantilla de seguimiento para aumentar la velocidad y la eficiencia.

Puede agregar una plantilla yendo a **`Dropdwons`** > **`Assistance`** > **`Followup templates`** o mediante el seguimiento del ticket directamente haciendo clic en el **`+`** junto al ![](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8w6X8VPJfVlUYFsFm7wF/followup_template.svg)

* Agregue un **Nombre** (que aparecerá en las listas desplegables);
* Agregue un comentario (opcional);
* Elija la fuente (Directo, Correo electrónico, Formulario, Mesa de ayuda, Otro, Teléfono, Escrito);
* Agregue un motivo de suspensión si es necesario (consulte [motivo de suspensión](https://help.glpi-project.org/glpi-12/assistance/tabs/pending-reason.md));
* Defina la visibilidad del seguimiento (privado[^1]/público);
* Escriba su seguimiento;
* Haz clic en **`+ Add`**;
* Después de grabar, puedes agregar una traducción.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/w8BdUTozQDX9n0u1sYsd/add_template_followup.png" alt=""><figcaption><p>Seguimiento de plantilla</p></figcaption></figure>

[^1]: Solo las personas autorizadas para ver las tareas privadas (**`Administration`** > **`Profiles`** > *`My_profile`* > **`Assistance`** > **`Follow-ups/Tasks`**) podrán verlas.


---