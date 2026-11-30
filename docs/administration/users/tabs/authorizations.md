> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/users/tabs/authorizations.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Autorizaciones

Las autorizaciones corresponden a los derechos y permisos asignados a usuarios o grupos para acceder a diferentes funciones o módulos. Le permiten definir con precisión quién puede ver, crear, modificar o eliminar datos (ticket, activos, presupuestos, etc.). Las autorizaciones se gestionan a través de perfiles y garantizan la seguridad, la confidencialidad y la distribución adecuada de las responsabilidades en la gestión del entorno GLPI.

!!! info
    Para obtener detalles sobre la autorización, vaya a [perfiles](https://help.glpi-project.org/glpi-12/administration/profiles/profiles.md)

![Authorization - Global view](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8nydM1GqnlkG32mQrnRJ/authorization_global_view.png)

!!! info
    **Información sobre abreviaturas**

    Podrá ver en la sección "*perfiles*", como en el ejemplo anterior, las letras R y D.

    **R** = Recursivo

    Esto significa que el perfil tiene acceso a todas las entidades hijas adjuntas.

    **D** = Dinámico

    Esto significa que la autorización se agregó a través de una regla de autorización. Si se modifica esta regla, la autorización también cambiará la próxima vez que el usuario inicie sesión.

## Agregar una autorización

Para agregar una autorización, seleccione:

* la entidad
* el perfil
* la recursividad

![Add authorization](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ifMuP14cR4ndkIu76UtE/add_authorization.png)

## Eliminar una autorización

Para eliminar una autorización, utilice la acción masiva.

![delete authorization](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/M6wNffMJMAk4D7htwsMj/delete_authorization.png)


---