[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tools/reminders.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Recordatorios

Un recordatorio en GLPI es un texto simple con archivos adjuntos; permite transmitir información a otros usuarios de la plataforma.

Un recordatorio se caracteriza por:

* una vida útil;
* un estado;
* la posibilidad de aparecer en el horario;
* sus objetivos.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-b5c6b45bae920b0b301e6eea6feb14715423a7a3%2Fglobal-view.png?alt=media" alt=""><figcaption><p>Vista global</p></figcaption></figure>

Los recordatorios creados aparecerán posteriormente en la página de inicio de GLPI.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f2db6283be5baaf7fec9530438e0cfa212514975%2Fpersonnal-view.png?alt=media" alt=""><figcaption><p>Perspectiva personal</p></figcaption></figure>

y en el calendario de usuarios objetivo, si se ha seleccionado una fecha.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-023744486ab36829bf3b3230b2367236ec347264%2Fplanning.png?alt=media" alt=""><figcaption><p>Vista de planificación</p></figcaption></figure>

!!! info
    Es posible añadir una fecha de inicio y una fecha de fin para cada recordatorio. Si no se especifica una fecha de inicio, el recordatorio será visible inmediatamente hasta su fecha de fin. Si no se especifica una fecha de fin, el recordatorio será visible permanentemente desde su fecha de inicio.

    Añadir un recordatorio al calendario lo hace visible para los usuarios objetivo del recordatorio: el propietario para un recordatorio personal, todos los calendarios de los usuarios para un recordatorio público. Un recordatorio programado no se elimina después de su fecha de fin.

***

## Documentos

La información adicional se almacena como documentos externos, que son archivos que se suben a GLPI. En [Documentos]( fila, los documentos pueden asociarse y desconectarse del elemento seleccionado. https://help.glpi-project.org/glpi-12/management/documents.mdgestión de documentos)** estos se tratan en otro capítulo.

También es posible crear rápidamente un documento a través de esta pestaña, especificando el archivo deseado y, opcionalmente, el campo en el que se debe colocar el nuevo documento. El nombre del documento creado se basará en el nombre del archivo añadido.

!!! info
    Cuando eliminas un documento de esta pestaña mediante acciones masivas, solo eliminas el enlace entre el objeto y el documento; el documento en sí sigue presente.

***

## Objetivo

Una notificación es privada por defecto y, por lo tanto, solo es visible para su autor.

Para que una notificación sea visible para otros usuarios (notificación pública), es necesario agregar objetivos a esta notificación. Los posibles objetivos son la entidad, el perfil, el grupo o los usuarios.

Una notificación pública es visible para los usuarios asociados con un perfil, si ese perfil tiene permiso de lectura para las notificaciones públicas.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-cd986391548dec6c2f562fe74326ecda7cdfee27%2Ftarget%20(1).png?alt=media" alt=""><figcaption><p>Lista de objetivos</p></figcaption></figure>

***

## Traducciones

Puede traducir sus recordatorios a varios idiomas. Si no hay ningún idioma disponible en el idioma del usuario, el recordatorio se mostrará en el idioma en el que se creó.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-6f47288f915b0c69e8c950e4bad4ba1889bec6ca%2Ftranslations.png?alt=media" alt=""><figcaption><p>Añadir una traducción</p></figcaption></figure>

***

## Historia

El *Historia* El indicador se utiliza para mostrar todos los cambios realizados en un elemento. La siguiente información sobre los cambios está disponible:

* ID del cambio.
* Fecha y hora del cambio.
{% hint style="info" %}Usuario que realizó el cambio. Si este campo no está completado, significa que la acción se realizó automáticamente (por ejemplo, actualización automática del inventario).
*  Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa la diferencia entre el valor antiguo y el nuevo (por ejemplo, en el campo de ubicación: Cambio de la sede central a la oficina remota A), o la explicación de la acción que se llevó a cabo (por ejemplo, Desinstalación de software: "Gimp 2.0").

*
Para listas desplegables o objetos con una relación padre/hijo, un cambio en el objeto hijo se mostrará en el historial del elemento padre.
{% endhint %}

***

## Todo

Para un elemento, toda la información se muestra en una sola página desde *Todo* tab. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.