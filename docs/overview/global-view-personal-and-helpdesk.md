> Para consultar el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles añadiendo `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/overview/global-view-personal-and-helpdesk.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Vista global, personal y de mesa de ayuda

La visualización de columnas en una lista de objetos de GLPI se puede configurar según 3 vistas posibles: **global**, **personal**, complementadas por la vista **mesa de ayuda**, específica para el soporte.

* **Vista global**: La vista que se muestra por defecto para los perfiles con una interfaz estándar.
* **Vista personal**: Una vista que puede ser modificada por el usuario con un perfil que tenga una interfaz estándar. Esta vista reemplazará a la vista global (la cual se puede modificar o eliminar en cualquier momento).
* **Vista de mesa de ayuda**: Una vista específica para el soporte. Permite mostrar columnas para perfiles con una interfaz simplificada.

Estas vistas se pueden configurar utilizando el icono ![](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2F3ZQmCUmELhq6Uk9iiyjx%2Ftable-row.svg?alt=media\&token=9c3f25dc-bf1e-4d63-a0ae-182ce8914949)

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FjSSkTjgi6oez0KoOSHLY%2Fcustom-view-en.png?alt=media&amp;token=48c2bdd3-4050-4bca-8962-ef0bf55f85ce" alt=""><figcaption></figcaption></figure>

Cada vista se puede configurar desde el objeto en cuestión (computadoras, tickets, proyectos, etc.). Dependiendo de los permisos otorgados a los diferentes [perfiles](https://help.glpi-project.org/glpi-12/administration/profiles.md), será posible modificar la **vista global** para todos los usuarios.

La **vista personal** será modificada por el usuario para uno o más objetos elegidos.

La **vista de helpdesk** puede ser modificada por el usuario con los permisos necesarios.

{% hint style="success" icon="lightbulb-on" %}
Los permisos para modificar vistas se encuentran en **`Administration`** > **`Profiles`** > *Perfil_ de *My > **`Setup`** > **`Search result display`**
{% endhint %}


---