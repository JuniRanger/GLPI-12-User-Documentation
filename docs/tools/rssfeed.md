[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tools/rssfeed.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Alimentación RSS

GLPI le permite incluir fuentes RSS en la página de inicio de la herramienta.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f295a51d06200cf835a81e7a59219715530c555e%2Frss-personnal-view.png?alt=media" alt=""><figcaption><p>Vista personal de RSS</p></figcaption></figure>

Un feed RSS es, por defecto, personal y, por lo tanto, solo visible a su creador.

Para que un feed RSS sea público y visible para otros usuarios, deben agregarse destinatarios. Un destinatario es una entidad, un grupo, un perfil o un usuario.

!!! info
    Una fuente RSS pública es visible para los usuarios asociados a un perfil, siempre y cuando ese perfil tenga permiso de lectura para fuentes RSS públicas.

***

## Agregar fuentes

`+ Add`Para agregar una fuente RSS, haga clic en * ****
* Añadir la URL
* Marca tu feed como activo
* Puede seleccionar un valor en el **Número de elementos mostrados** campo

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-19e2891013b2de4bdd87304cd1656858235b02e1%2Frss-add-feed.png?alt=media" alt=""><figcaption><p>Añadir nueva fuente RSS</p></figcaption></figure>

***

## Eliminar canales

Puede hacer clic `Delete permanently`**** de la fuente en cuestión o utilice **acción masiva** para eliminar una o varias fuentes de alimentación simultáneamente.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-1ee898c09435e3d2a8ec5e60ea88dbd79a4b2f77%2Frss-delete-feed.png?alt=media" alt=""><figcaption></figcaption></figure>

***

## Contenido

Esta pestaña le permite ver el número de elementos que se muestran; este contenido es el que se muestra en la página de inicio.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-ad327bf1dd12acc4256789b45abc7052f3d5c84c%2Frss-content.png?alt=media" alt=""><figcaption><p>Contenido RSS</p></figcaption></figure>

***

## Objetivos

Esta pestaña le permite ver y modificar la lista de objetivos para el feed RSS.

Puede agregar entidades, grupos, perfiles y usuarios.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-d98fe6e8b1fb67052c7440599bfabc2aac3527de%2Frss-target.png?alt=media" alt=""><figcaption><p>Añadir objetivo</p></figcaption></figure>

***

## Historia

El *Historia* El indicador se utiliza para mostrar todas las modificaciones realizadas a un elemento. La siguiente información sobre las modificaciones está disponible:

* ID de modificación.
* Fecha y hora de la modificación.
{% hint style="info" %}Usuario que realizó la modificación. Si este campo no está completado, significa que la acción se realizó automáticamente (por ejemplo, actualización automática del inventario).
*  Campo que fue modificado.
* Descripción de la modificación que se realizó.

La descripción de la modificación representa la diferencia entre el valor antiguo y el nuevo (por ejemplo, en el campo de ubicación: Cambio de "Sede" a "Oficina Remota A"), o la explicación de la acción que se llevó a cabo (por ejemplo, "Desinstalación de software: "Gimp 2.0").

*
Para listas desplegables o objetos con una relación padre/hijo, la modificación del hijo se mostrará en el historial del elemento padre.
{% endhint %}

***

## Todo

Para un elemento, toda la información se muestra en una sola página desde el *Todo* tab. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.