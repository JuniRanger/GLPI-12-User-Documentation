> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/profiles/administrationtab.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Pestaña Administración

## Permisos de administración

No se enumerarán los 7 permisos estándar (consulte la [Descripción de permisos](https://help.glpi-project.org/glpi-12/administration/profiles/profiles.md)).

!!! warning
    Algunos permisos seaplican de forma global en GLPI, otros permisos se pueden delegar localmente. Esto se indica mediante el color de las zonas de permisos, como se describe en la imagen a continuación.

    Por ejemplo, los Perfiles se definen para todas las Entidades; por otro lado, las Reglas de negocio pueden variar de una Entidad a otra.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lzCSMRfFEUdq83nMUqNq/right_legend.png" alt="../images/legend.png"><figcaption><p>Zonas de permisos</p></figcaption></figure></div>

### Permisos de usuario

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ibWukGPkLU2KgGgNgpMi/authorizations_administration.png" alt="../images/administration.png"><figcaption><p>Permisos de usuario</p></figcaption></figure>

* **Lectura de Autenticación**: agrega un campo en el formulario de usuario que indica el método de autenticación, así como la fecha de la última sincronización.
* **Agregar externo**:
  * Permite la importación o sincronización de un usuario.
  * Agrega un botón *...Desde una fuente externa* antes de la lista de usuarios.
* **Actualizar autenticación, sincronización y 2FA**:
  * Muestra una pestaña de *Sincronización* en el usuario que permite cambiar el método de autenticación y forzar la sincronización.
    * Agrega un botón *Vínculo de directorio LDAP* antes de la lista de grupos;
  * Muestra una pestaña *Vínculo de directorio LDAP* en el grupo que contiene la información que permite a GLPI encontrar el grupo y sus usuarios en el directorio LDAP;
  * Muestra la pestaña de Autenticación de doble factor (2FA) en las preferencias del usuario para permitir la adición, modificación o eliminación de la autenticación de doble factor;

#### Permisos de Entidad

* **Actualizar Parámetros**: permite modificar los datos de la pestaña *Asistencia* en la entidad.
* **Leer Parámetros**: permite ver los datos en la pestaña *Asistencia* en la entidad.

### Permisos de inventario

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/4lKkcNlygXvSySutDdLX/authorizations_inventory.png" alt=""><figcaption><p>Permisos de inventario</p></figcaption></figure>

Los permisos de inventario le permiten autorizar, por ejemplo, el acceso de lectura y/o escritura al inventario, identificadores SNMP, agentes de inventario, etc. Estas autorizaciones están destinadas a los responsables de la infraestructura de TI.

### Permisos de reglas de negocio

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/jT9vAJVVMWfZtjJMEa0d/authorizations_rules.png" alt="../images/rules.png"><figcaption><p>Permisos de reglas</p></figcaption></figure>

Esta sección le permite otorgar o denegar el acceso a las reglas de negocio para tickets, cambios, asignación de computadoras a una ubicación, etc.

* **Reglas de negocio superiores**: muestra una pestaña **applied rules (entity name)** en las reglas de negocio para tickets. Esta pestaña enumera todas las reglas ejecutadas de las Entidades superiores.

### Diccionario de desplegables

Permite el acceso a uno o más elementos en **`Dropdown`** > **`Dictionary`**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/h9fwO4EmoXS5tT3q8j8A/authorizations_dictionnary.png" alt="../images/dictionaries.png"><figcaption><p>Permisos de diccionarios</p></figcaption></figure>


---