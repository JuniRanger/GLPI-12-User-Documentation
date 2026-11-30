> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/profiles/profiles.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Perfiles de usuario

El perfil es central en la configuración de GLPI: el perfil es la clave para otorgar permisos a los usuarios y para asegurar y aislar los datos.

Un perfil está asociado con:

* un usuario
* una Entidad, de manera **recursiva** o **dinámica**

Para permitir que los permisos se transmitan a las Entidades hijas, el perfil debe estar asociado de forma recursiva.

## Perfiles predeterminados

Se pueden asociar diferentes perfiles al mismo usuario, según las Entidades y sin importar la relación entre estas Entidades: esto se puede lograr agregando el perfil al usuario para cada Entidad donde el perfil del usuario deba ser diferente.

De forma predeterminada, hay 7 perfiles preinscritos en GLPI:

* **Super-Admin**: A este perfil se le otorgan **todos** los permisos

!!! danger
    si se elimina el perfil de superadministrador o si se asocia la **interfaz simplificada** a este perfil, el acceso a la configuración de GLPI podría perderse permanentemente.

* **Admin**: Este perfil tiene derechos de administración para todo GLPI. Se le aplican algunas restricciones a nivel de la configuración de reglas, Entidades, así como otros elementos que pueden alterar el comportamiento de GLPI.
* **Supervisor**: Este perfil incorpora los elementos del perfil *Technician* agregando elementos que permiten la gestión de un equipo y su organización (asignación de tickets, etc.).
* **Technician**: Este perfil corresponde al que se utiliza para un técnico de mantenimiento, con acceso de lectura al inventario y a la mesa de ayuda para procesar tickets.
* **Hotliner**: Este perfil corresponde al que se podría asignar a un servicio de soporte telefónico; permite abrir tickets y darles seguimiento, pero no estar a cargo de ellos como puede estarlo un *Technician*.
* **Observer**: Este perfil tiene permiso de lectura para todos los datos de inventario y gestión. En términos de asistencia, puede abrir un ticket o asignársele uno, pero no puede administrar esta sección (asignar un ticket, tomar un ticket...).
* **Autoservicio**: Este perfil es el más limitado. También es el único que tiene una interfaz diferente, la [interfaz simplificada](https://help.glpi-project.org/glpi-12/welcome-to-glpi-12/interfaces.md), en contraste con la **interfaz estándar**. Sin embargo, puede declarar un ticket, agregar un seguimiento, consultar la base de conocimiento o reservar un Activo. Este perfil se establece como el perfil predeterminado.
* **De solo lectura** : Este perfil, como su nombre lo indica, solo tiene acceso de solo lectura. Es un perfil dedicado a quienes supervisarán no solo el ciclo de servicio, sino también toda la administración y configuración del sistema, sin agregar ni cambiar ningún parámetro".

## Descripción de permisos

Al crear su perfil, primero se le pedirá que seleccione las opciones básicas:

* **Nombre**
* **Perfil predeterminado**: el perfil que se asignará por defecto cuando un nuevo usuario inicie sesión (a menos que se aplique una regla de autorización específica, consulte [reglas](broken://pages/TCjVpW3j6tXwun8OxcS5#rules-for-assigning-authorizations-to-a-user))
* **Interfaz del perfil**: Estándar o simplificada (consulte más información sobre [perfiles predeterminados](#default-profiles))
* **Actualizar la propia contraseña**
* **Formulario de creación de ticket al iniciar sesión**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/jQAIFrgUi0cM512wOS3R/add_new_profile.png" alt=""><figcaption></figcaption></figure>

Una vez que se haya creado el perfil, será posible establecer los permisos en las distintas funcionalidades de GLPI. Ocho pestañas correspondientes a los diferentes menús de GLPI están disponibles para administrar este conjunto de permisos y se describen a continuación.

Los diferentes permisos de un objeto se enumeran en la línea de su nombre. Para activar un permiso, se debe marcar la casilla correspondiente y viceversa, para eliminar un permiso se debe desmarcar la casilla.

!!! warning
    No se realiza ninguna deducción de permisos; por ejemplo, para poder modificar un objeto, también se debe otorgar el permiso de lectura.

Permisos después de la migración: la migración toma los permisos antiguos por completo, independientemente del propósito, y activa los valores correspondientes en el nuevo sistema. El permiso de *Escritura* anterior se transforma en *Lectura*, *Actualización*, *Creación*, *Eliminación* y *Purgar* para la mayoría de los objetos y debe refinarse si es necesario. Para otros, los permisos se agrupan por objeto, por ejemplo, los permisos de FAQ son permisos del objeto Base de conocimiento.

Algunos permisos son estándar para todos los objetos:

* **Read**: permite mostrar un objeto; a menudo también es este permiso el que muestra o no el objeto en los diferentes menús.
* **Update**: permite mostrar los datos de un objeto.
* **Create**: permite crear un nuevo elemento del tipo del objeto.
* **Delete**: permite enviar el objeto a la papelera. Si este permiso no está presente, significa que el objeto no tiene papelera.
* **Purge**: elimina el objeto de la papelera y, por lo tanto, de forma permanente de la base de datos. Por lo tanto, los permisos se pueden refinar entre la eliminación temporal (enviar a la papelera) y la eliminación permanente (purgar la papelera).
* **Read notes**: permite mostrar la pestaña *Notes*, si el objeto tiene una.
* **Update notes**: permite modificar el contenido de una nota o eliminarla.

## Las diferentes pestañas

!!! info
    La visualización de la gestión de perfiles depende del perfil del usuario conectado. Por lo tanto, puede variar según el perfil.

### Activos

Los 7 permisos estándar descritos anteriormente se aplican a los elementos de la pestaña **Activos**.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/QxQzP0ApRA4FeCDxl0By/asset_authorizations.png" alt="../images/assets.png"><figcaption><p>Autorizaciones de activos</p></figcaption></figure>

El permiso **Internet** se aplica a:

* El campo IP de un puerto de red
* La asociación o disociación de un nombre de red a un puerto de red
* La parte de Internet de los menús desplegables (redes IP, dominios de internet, redes WiFi, nombres de red)

### Asistencia

Esta pestaña gestiona los permisos sobre tickets, seguimientos, tareas, validaciones, asociaciones, problemas y cambios. También gestiona la visibilidad de las estadísticas y los calendarios, así como la asignación de una plantilla al perfil.

<a href="https://help.glpi-project.org/glpi-12/administration/profiles/assistancetab.md" class="button secondary">Ir a la pestaña Asistencia</a>

### Ciclo de vida

Esta pestaña gestiona los permisos sobre el ciclo de vida del estado de los tickets, problemas y cambios.

<a href="https://help.glpi-project.org/glpi-12/administration/profiles/lifecyclematrix.md" class="button secondary">Ir a Ciclo de vida</a>

### Gestión

Los 7 permisos estándar descritos anteriormente se aplican a los elementos de la pestaña **Management**.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/cr5sP85SwlL6gOKXAqgY/authorizations_management.png" alt="../images/management.png"><figcaption><p>Permisos sobre gestión</p></figcaption></figure>

!!! warning
    Los permisos sobre **Financial and administrative information** también se aplican a los objetos que contienen información financiera; por ejemplo, no está permitido purgar una computadora que contenga información financiera si al perfil no se le ha concedido el permiso *Purge* sobre la información financiera.

### Herramientas

Esta pestaña administra los permisos sobre notas, fuentes RSS, marcadores públicos, reportes, reservaciones, base de conocimiento, así como proyectos y tareas de un proyecto.

<a href="https://help.glpi-project.org/glpi-12/administration/profiles/toolstab.md" class="button secondary">Ir a la pestaña Herramientas</a>

### Administración

Esta pestaña administra los permisos sobre usuarios, entidades y reglas de negocio en tickets.

<a href="https://help.glpi-project.org/glpi-12/administration/profiles/administrationtab.md" class="button secondary">Ir a la pestaña Administración</a>

### Configuración

Esta pestaña administra los permisos sobre la configuración (listas desplegables, personalización, clientes OAuth, etc.)

<a href="https://help.glpi-project.org/glpi-12/administration/profiles/configurationtab.md" class="button secondary">Ir a la pestaña Configuración</a>

### Seguridad

Esta pestaña le permite aplicar 2FA[^1] para ciertos Perfiles.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/RhusGPIVcoy8FqCW4TcF/authorizations_security.png" alt=""><figcaption></figcaption></figure>

* **Aplicar 2FA**: Para forzar el uso de 2FA de manera global;
* **Sufijo de 2FA**: Texto que se agregará entre paréntesis después del nombre del emisor en la visualización (**`Setup`** > **`General`** > **`Security`**).

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/VjRxHiub5ADT9q63DknN/authorizations_security_2fa.png" alt=""><figcaption></figcaption></figure>

### Usuarios

Esta pestaña lista a todos los usuarios y las entidades en las que se encuentran posicionados.

* *"D"* significa que los permisos se han asignado de forma dinámica;
* *"R"* significa que los permisos son recursivos desde la entidad de asignación.

Puede eliminar a un usuario del perfil usando el botón **`Actions`**.

### Historial

<a href="https://help.glpi-project.org/glpi-12/tabs/historical.md" class="button secondary">Ir a Historial</a>

### Todos

<a href="https://help.glpi-project.org/glpi-12/tabs/all.md" class="button secondary">Ir a Todos</a>

[^1]: Autenticación de dos factores


---