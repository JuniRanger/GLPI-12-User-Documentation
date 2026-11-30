[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tabs/common_fields/group.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
![user](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/PyrvTOZ55yNhQ50DVHGp/group.png)Grupo

Este campo, al igual que el campo de usuario, corresponde a la pertenencia del objeto de GLPI. Puede agregar un grupo manualmente o crear un grupo directamente utilizando este campo.

Para los grupos creados a partir de AD/LDAP(S) o SCIM, consulte sus procedimientos internos.


# 

***

## Crear un grupo

* Para crear un grupo, haga clic en **+ Añadir**
* Si es necesario, marque la casilla. **Entidades secundarias** (este grupo será visible en la subentidad de la que está dentro)
* Introduzca **Nombre**
* A **Código** (opcional)
* Seleccione si este grupo es **Hijo de**
* Seleccione sí o no para **Miembro recursivo** (si está habilitado, los miembros de este grupo también se convertirán en miembros implícitos de sus grupos hijos)
* Puede definir si este grupo puede **visible en un ticket** (como solicitante, observador, asignado a, tarea, puede ser notificado)
* Defina si el grupo puede ser **gestor de un proyecto**
* Seleccione si este grupo **puede contener** **Elementos** y/o **Usuarios**
![user](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/OMCSzr4L5wiC7TNOR2o7/add-group-1.png)Haz clic * + Añadir**

**

![user](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8MxXJ4gJ59rzswkYl0y5/add-group-2.png)

* En esta ventana, debe agregar usuarios. **Usuarios** seleccionar los que desees asociar al grupo (preferir usuarios con un perfil técnico o superior)

![add user in group in charge](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/BKEcUHmeSloWZiHsW7DA/add-users-in-group.png)

1. Seleccionar **usuario**
2. Definir esto: ¿puede ser utilizado por este usuario? **Gestionar** grupo (agregar/modificar miembros, nombre, etc.)
3. si o no, autorizar **Persona designada** derechos (puede crear un ticket para el grupo)
4. **Añadir** tu grupo

Una vez que hayas creado un grupo, puedes crear otro o seleccionar el que acabas de crear de la lista desplegable.

***

## Eliminar un grupo

Para eliminar un grupo, utilice la acción masiva con ![delete location](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/o1X7A4RQl6M0HMJpIhK5/delete-location.png)Acciones** botón

**

O bien, ingrese al grupo que desee y haga clic en ![delete location](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/SG1RLTiC9gAPUvni0Cqq/delete-individual-group.png)Eliminar permanentemente{% hint style="info" %}

**

**
Para obtener más información, consulte [grupos](https://help.glpi-project.org/glpi-12/administration/groups.md)
{% endhint %}


---