> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/users/users.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Usuarios

La pestaña Usuarios le permite administrar su información (correo, nombre, autorización, etc.).

!!! warning
    Es posible que cierta información no se pueda editar dependiendo de cómo se haya importado el usuario. Por ejemplo, la dirección de correo electrónico de un usuario importado desde un LDAP(S) no se puede modificar.

![Global view user](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-eb68ed6d363a3ea5ba830ddc0fbed89b4fb09033%2Fuser-view.png?alt=media)

!!! tip
    Puede importar usuarios. Puede consultar [importar usuarios](https://help.glpi-project.org/glpi-12/administration/users/usersimport.md)

Es posible desactivar un usuario si es necesario. Si se desactiva, el usuario ya no se puede seleccionar en los menús desplegables de tickets o inventarios, pero mantiene los elementos y tickets asociados. Las fechas de validez también pueden definir el intervalo de tiempo de actividad del usuario: la cuenta de usuario se considerará activa solo después de la fecha de inicio y/o antes de la fecha de finalización. Ambas fechas se pueden definir de forma independiente.

Se puede agregar una foto manualmente o importarla automáticamente desde un directorio (consulte [Autenticar usuarios con LDAP](https://help.glpi-project.org/glpi-12/setup/authentication/ldap.md)).

***

## Suplantar identidad

Para fines de depuración o administrativos, es posible que una cuenta de "superadministrador" (o cualquier perfil con permisos de configuración) tome temporalmente la propiedad de la cuenta de otro usuario sin conocer su contraseña. Hay un icono disponible en la parte superior del formulario del usuario para realizar esta acción.

A tener en cuenta:

* Se mostrará un banner especial de manera permanente mientras la función esté activa y le permitirá salir de este modo.
* Después de salir, el usuario recuperará su sesión tal como estaba antes de usar la función.
* El historial de las acciones realizadas por el administrador aparecerá con una nota especial: "usuario (xxx) suplantado por el administrador (yyy)".

!!! warning
    La suplantación de identidad permite a los usuarios cuyo perfil actual sea superior o tenga los mismos privilegios que todos los perfiles del otro usuario. Por ejemplo, un técnico con este derecho podría suplantar a usuarios de autoservicio pero no a administradores. Esto es principalmente para evitar la escalada de privilegios.

***

## Vcard

Puede descargar la vcard de un usuario mediante este icono:

En un formulario de visualización, está disponible la siguiente información:

### Información del usuario

* **Inicio de sesión**\* : Se utiliza para iniciar sesión en GLPI.
* **Apellido**\*
* **Nombre**
* **Zona horaria**: por defecto "*usar la configuración del servidor*". Si la zona horaria no está activa, ir a [zona horaria](https://glpi-install.readthedocs.io/en/latest/timezones.md#timezones)
* **Activo**
* **Válido desde**
* **Válido hasta**
* **Autenticación**\* : Indica la fuente de autenticación (base de datos interna, LDAP u otra)
* **Categoría**
* **Título**
* **Comentarios**
* **Número administrativo**
* **Ubicación**
* **Perfil predeterminado**
* **Entidad predeterminada**
* **Grupo predeterminado**
* **Supervisor**

### Contact information

* **Emails**\*
* **Teléfono**
* **Teléfono móvil**
* **Teléfono2**

### Contraseña y claves de acceso

* **Token de API**
* **Contraseña**

(\*) Si el usuario fue importado por un proveedor (LDAP, SCIM, etc.), esta información no se puede modificar manualmente.

***

## Autorizaciones

Esta pestaña permite administrar las autorizaciones del usuario. Una pestaña de resumen muestra las autorizaciones ya asignadas al usuario.

<a href="broken://pages/1t9ENWF5ktLXnbDv6Y7g" class="button secondary">Ir a Autorizaciones</a>

***

## Grupos

Esta pestaña enumera los grupos asociados al usuario. La tabla incluye el nombre del grupo, si el grupo es dinámico (es decir, vinculado a un servicio de directorio) y si el usuario es delegado o gerente del grupo.

Si se otorga el permiso para modificar la autorización del usuario, también es posible asignar un grupo al usuario desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/administration/groups.md" class="button secondary">Ir a Grupos</a>

***

## Configuración

Esta pestaña permite editar la configuración del usuario. Para poder modificar los datos en esta pestaña, se debe otorgar la autorización de modificación de la configuración general.

La información modificada en esta pestaña tiene prioridad sobre la [configuración general](https://help.glpi-project.org/glpi-12/setup/general/default_values.md) de glpi

<a href="https://help.glpi-project.org/glpi-12/manage-my-preferences/manage-my-preferences.md" class="button secondary">Ir a Preferencias</a>

***

## Elementos utilizados

Elementos utilizados enumera los elementos para los cuales el usuario está definido en el campo *Usuario* del elemento (computadora, monitor, periférico, etc.) o para los cuales el usuario es miembro del grupo definido en el campo *Grupo* del elemento.

***

## Elementos administrados

Elementos administrados enumera los elementos para los cuales el usuario está definido en el campo *Técnico a cargo* del elemento o para los cuales el usuario es miembro del grupo definido en el campo *Grupo a cargo* del elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md" class="button secondary">Ir a Técnico a cargo</a>

***

## Consumibles

Consumibles enumera todos los elementos asignados al usuario.

<a href="https://help.glpi-project.org/glpi-12/assets/consumables.md" class="button secondary">Ir a Consumibles</a>

***

## Tickets creados

Tickets hace referencia a todos los tickets creados por el usuario.

<a href="https://help.glpi-project.org/glpi-12/assistance/tickets.md" class="button secondary">Ir a Tickets</a>

***

## Problemas creados

Problemas hace referencia a todos los problemas creados y asignados al usuario.

<a href="https://help.glpi-project.org/glpi-12/assistance/problems.md" class="button secondary">Ir a Problemas</a>

***

## Cambios creados

Cambios hace referencia a todos los cambios creados y asignados al usuario.

<a href="https://help.glpi-project.org/glpi-12/assistance/changes.md" class="button secondary">Ir a Cambios</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Reservaciones

Esta pestaña enumera las reservaciones pasadas, actuales y futuras del usuario. Para poder ver esta pestaña, se debe otorgar la autorización de lectura sobre la gestión de reservaciones.

<a href="https://help.glpi-project.org/glpi-12/tools/reservations.md" class="button secondary">Ir a Reservas</a>

***

## Sincronización

Esta pestaña se muestra si se otorga el derecho *Actualizar autenticación y sincronización*. Permite cambiar el método de autenticación del usuario y forzar su sincronización.

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo del objeto GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Certificados

Vincule un certificado a su registro. Puede administrar los certificados en **`Management`** > **`Certificates`**

<a href="https://help.glpi-project.org/glpi-12/management/certificates.md" class="button secondary">Ir a Certificados</a>

***

## Licencias

Las licencias desempeñan un papel importante en la gestión del software utilizado en una organización. Permiten administrar los derechos de uso de software, saber quién está usando una licencia, cuántas están disponibles y cuántas se están utilizando. GLPI permite asociar costos a las licencias, lo que facilita la gestión presupuestaria. Las licencias se pueden vincular a equipos (computadoras, servidores, etc.) o a usuarios específicos, para saber quién está usando qué. También es posible configurar alertas de caducidad.

Aquí están los campos disponibles en esta pestaña:

* Nombre
* Número de serie
* Número
* Elementos afectados
* Tipo
* Versión de compra
* Versión en uso
* Expiración
* Estado

<a href="https://help.glpi-project.org/glpi-12/management/licenses.md" class="button secondary">Ir a Licencias</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de administrar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.
* Documentos

La pestaña [documento](https://help.glpi-project.org/glpi-12/management/documents.md) permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Historial

La pestaña *Historial* se usa para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambio de Oficina Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---