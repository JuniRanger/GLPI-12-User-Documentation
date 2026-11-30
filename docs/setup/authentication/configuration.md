> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible en [Markdown](https://help.glpi-project.org/glpi-12/setup/authentication/configuration.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Configurar autenticación externa

Este menú permite configurar los ajustes generales para la integración con fuentes de autenticación externas.

Para poder utilizar estas fuentes de autenticación externas, las extensiones correspondientes deben activarse primero en la configuración de PHP. No hay límite en el número de fuentes externas configuradas en la aplicación.

Para utilizar la capacidad de GLPI de crear automáticamente usuarios presentes en las fuentes de autenticación externas, es necesario activarla en el menú Configuración > Autenticación > Configuración.

![Authentication configuration menu](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/BcoDfFOwSIEZL94ypMOK/external_authentication.png)

Los directorios LDAP también permiten rechazar la creación de usuarios que no tienen autorizaciones. La eliminación de un usuario del directorio también puede provocar una acción como mover el usuario a la papelera, eliminar sus permisos o desactivarlo. También tiene la opción de especificar cómo manejar los usuarios que fueron eliminados previamente del directorio pero ahora se han restaurado. Puede configurar la acción de restauración para no hacer nada, restaurar al usuario desde la papelera o volver a activar al usuario.

También es en este nivel donde se establece la zona horaria de GLPI.

## Configurar autenticación externa

Este menú permite configurar los ajustes generales para la integración con fuentes de autenticación externas.

Para poder utilizar estas fuentes de autenticación externas, las extensiones correspondientes deben habilitarse primero en la configuración de PHP. No hay límite en el número de fuentes externas configuradas en la aplicación.

Para utilizar la capacidad de GLPI de crear usuarios automáticamente que estén presentes en las fuentes de autenticación externas, es necesario habilitarla en el menú `Configuration` > `Authentication` > `Configuration`.

Los directorios LDAP también permiten autorizar o rechazar la creación de usuarios que no tienen permisos.

La eliminación de un usuario del directorio también puede desencadenar varias acciones:

* **Usuario**:
  * No hacer nada
  * Desactivar
  * Mover a la papelera
* **Grupos**:
  * No hacer nada
  * Eliminar grupos dinámicos
  * Eliminar todos los grupos
* **Permissions**:
  * No hacer nada
  * Eliminar permisos dinámicos
  * Eliminar todos los permisos

También tiene la opción de especificar cómo manejar a los usuarios que han sido eliminados previamente del directorio pero ahora se restauran. Puede definir la acción de restauración:

* No hacer nada
* Restaurar (eliminar de la papelera)
* Habilitar

También es a este nivel donde se define la zona horaria de GLPI.

Las fuentes de autenticación externa que se pueden utilizar en GLPI son:

* Directorios LDAP
* Servidores de correo electrónico
* Servidor CAS
* Certificado x509
* Delegar la autenticación al servidor web

Las fuentes de autenticación externa que se pueden utilizar dentro de GLPI son:

* [Directorios LDAP](https://help.glpi-project.org/glpi-12/setup/authentication/ldap.md)
* [Servidores de correo electrónico](https://help.glpi-project.org/glpi-12/setup/authentication/imap.md)
* [Servidor CAS](#auth_cas)
* [Certificado x509](#auth_x509)
* [Delegar la autenticación al servidor web](#auth_other)