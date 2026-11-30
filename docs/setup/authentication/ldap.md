> Para el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles añadiendo `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/authentication/ldap.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Directorios LDAP

GLPI puede interactuar con uno o más directorios LDAP[^1] para autenticar usuarios, controlar su acceso, recuperar su información personal e importar grupos.

Se admiten todos los directorios compatibles con LDAP v3. Esto también se aplica a **Active Directory** de Microsoft. No hay límite en la cantidad de directorios configurados. Sin embargo, cuanto mayor sea este número, más tiempo puede tardar la búsqueda de un nuevo usuario para autenticar.

Es posible importar y sincronizar usuarios de 2 formas:

* En la primera conexión, el usuario se crea en GLPI. Cada vez que se conecta, su información personal se sincroniza con el directorio. Si se utilizan receptores y hay un correo electrónico no asociado a un usuario existente, la dirección de correo desconocida se buscará en el directorio para crear el usuario asociado.
* En bloque, ya sea a través de la interfaz web o mediante el comando CLI `glpi:ldap:synchronize_users`.

!!! warning
    Si no hay ninguna configuración LDAP visible (o si ve un mensaje de error relacionado con esta sección), significa que el módulo LDAP para PHP no está instalado.

    En Linux, instale el paquete ldap para PHP (por ejemplo, `php-ldap` en Debian) y luego reinicie el servidor web.

    En Windows, debe descomentar la línea `extension=php_ldap.dll` en el archivo `php.ini` (ubicado en el directorio `apache/bin`) y luego reiniciar el servidor web.

El proceso de autenticación de usuarios se divide en 3 partes: autenticación, control de acceso y, finalmente, recuperación de datos personales.

***

### Autenticación LDAP

En la primera conexión del usuario, GLPI escaneará todos los directorios configurados hasta encontrar uno que contenga al usuario. Si la opción de importar usuarios desde una fuente externa está activa, el usuario se crea y se almacenan en la base de datos el identificador del método de conexión y el servidor LDAP.

Posteriormente, cada vez que el usuario se conecta, se autentica contra el directorio cuyo identificador está almacenado en GLPI. No se utilizan los otros directorios; si un usuario está deshabilitado en el directorio que utilizó previamente para conectarse, no podrá conectarse usando otra fuente de autenticación.

***

## Control de acceso

El control de acceso es la asignación de permisos a un usuario. Incluso si un usuario está autenticado contra el directorio, no necesariamente está autorizado para iniciar sesión en GLPI.

Este mecanismo se basa en el uso de Reglas de asignación de autorización.

***

## Directorio LDAP

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/KURG2s8FT6cq46UBBJIx/ldap_glpi.png" alt=""><figcaption></figcaption></figure>

!!! info
    Existe una plantilla de preconfiguración de Active Directory que rellena previamente varios campos.

    Para cargarla, haga clic en el enlace **Active Directory** al agregar un directorio. El enlace **Default Value(s)** restablecerá los valores a su estado inicial.

* **Default Server**: Si tiene varios servidores LDAP configurados, solo puede establecer uno como predeterminado. Al elegir esta configuración, se eliminará del servidor donde se definió anteriormente.
* **Active**: Puede deshabilitar un LDAP sin tener que eliminarlo.
* **Server** y **Port**: Representan la dirección y el puerto del directorio LDAP.

  : GLPI puede conectarse a un directorio LDAP mediante una conexión LDAPS. Para habilitarla, anteponga `ldaps://` al campo del servidor y cambie el puerto al puerto LDAPS de su directorio LDAP (el predeterminado es 636).
* **Comments**: Agregue una nota o comentario a su directorio LDAP.
* **Connection Filter**: Permite restringir la búsqueda de usuarios en el directorio. Por ejemplo, si solo se permite que un conjunto específico de usuarios inicie sesión en GLPI, puede crear una condición para limitar la búsqueda a ese conjunto de usuarios.

  > Algunos ejemplos de filtros:
  >
  > * Un filtro LDAP clásico: `(objectclass=inetOrgPerson)`
  >
  > * Un filtro de Active Directory para devolver solo usuarios habilitados: `(&(objectClass=user)(objectCategory=person)(!(userAccountControl:1.2.840.113556.1.4.803:=2)))`
  >
  > > El ejemplo de filtro de Active Directory se completa automáticamente cuando se selecciona la plantilla de preconfiguración de Active Directory.
* **BaseDN**: La ubicación en el directorio desde la cual se realizarán las búsquedas.
* **Use bind**: Indica si se debe usar una operación de enlace básica al conectarse al servidor LDAP. Deshabilitar este comportamiento puede ser necesario cuando se usa una operación de enlace LDAPS.
* **RootDN**: El nombre distinguido de la cuenta de usuario para autenticarse en LDAP cuando no se usan enlaces anónimos.

!!! info
    RootDN y BaseDN distinguen entre mayúsculas y minúsculas y no deben contener espacios entre partes. Ejemplos:

    * `cn=Admin, ou=users, dc=mycompany` : incorrecto

    * `cn=Admin,ou=users,dc=mycompany` : correcto

* **Password**: La contraseña de la cuenta especificada (si la hay) en el campo RootDN.

* **Login Field**: El nombre del campo en el directorio LDAP correspondiente al identificador del usuario (p. ej., `uid` en LDAP o `samaccountname` en Active Directory).

* **Campo de sincronización**: El nombre del campo en el directorio LDAP utilizado para la sincronización. Este campo debe ser único para cada usuario (p. ej., `employeeuid` en LDAP o `objectguid` en Active Directory).

Los parámetros a completar son simples. Por ejemplo:

* Servidor: `ldap.mycompany.fr`
* BaseDN: `dc=mycompany,dc=fr`

Esto debería ser suficiente si se permiten enlaces anónimos. De lo contrario, y si no todos los usuarios se encuentran en el mismo DN, será necesario especificar el DN de un usuario autorizado y su contraseña mediante los parámetros RootDN/Contraseña. Para Active Directory, es obligatorio especificar una cuenta que tenga derecho a autenticarse en el dominio.

!!! info
    Si algunos usuarios tienen restricciones para conectarse a ciertas máquinas configuradas en su perfil de Active Directory, puede aparecer un error de "usuario no encontrado". La solución consiste en agregar el servidor de Active Directory a la lista de equipos a los que se permite conectar al usuario.

!!! warning
    No olvide habilitar su directorio y establecerlo como predeterminado (si lo desea) si tiene varios directorios.

***

## Prueba

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ipnU9EEKYqEfrp6fMrxo/test_ldaps.png" alt=""><figcaption></figcaption></figure>

Permite probar la configuración definida en la pestaña Directorio LDAP.

El mensaje **Prueba de conexión exitosa** indica que GLPI pudo conectarse al directorio LDAP con la información proporcionada (host, puerto, cuenta de usuario).

Ahora es momento de importar usuarios. Para ello, es necesario verificar los demás parámetros (filtro de conexión, campo de inicio de sesión, etc.).

***

## Usuarios

Permite configurar cómo se establecerá el vínculo entre los campos del directorio y los campos de GLPI. La mayoría de los campos se asignan automáticamente, pero aún pueden modificarse.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lw0vlvH9Q4Q6wg9B0kKV/user_tab_ldap.png" alt=""><figcaption></figcaption></figure>

!!! info
    Puede usar un nombre de campo o una expresión que contenga varios %{fieldName}\
    Ejemplo para la ubicación: %{city} > %{roomnumber}

***

## Grupos

Permite configurar el método para recuperar grupos del directorio LDAP.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Z7qE6Oe0qzp8dkq7snSd/group_tab_ldap.png" alt=""><figcaption></figcaption></figure>

* **Tipo de búsqueda**: permite buscar grupos dentro de usuarios, dentro de grupos (para grupos anidados, por ejemplo), o ambos.
* **Atributo de usuario que contiene sus grupos**: Especifique el atributo utilizado para la búsqueda (p. ej., **`memberof`**)
* **Filtro para buscar en grupo**: Filtre la búsqueda para evitar que se devuelvan ciertos grupos (p. ej., no devolver grupos creados por defecto por Windows **`(&(objectClass=user)(objectCategory=person)(!(userAccountControl:1.2.840.113556.1.4.803:=2)))`**)
* **Atributo de grupo que contiene sus usuarios**: Atributo utilizado para la búsqueda de usuarios (p. ej., **`member`**)
* **Usar DN en la búsqueda**: Si esta opción está **habilitada**, GLPI usará el **DN completo (Distinguished Name)** del usuario en la consulta LDAP para encontrar los grupos de los que es miembro. GLPI busca grupos donde el `member` atributo (o equivalente) contiene este **DN completo**. Si esta opción está **deshabilitada**, GLPI usa un **identificador simple** en su lugar (a menudo el `uid` o `sAMAccountName` dependiendo del esquema LDAP).

***

## Información avanzada

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/xduIOL2K6lGD1jGoeDYr/advanced_information_ldap.png" alt=""><figcaption></figcaption></figure>

* **Usar TLS**: usar el protocolo TLS para la sincronización LDAP(S)
* **Zona horaria del directorio LDAP**: si el servidor que aloja el directorio LDAP está en una zona horaria diferente a GLPI, debe modificar la variable **Zona horaria** para tener en cuenta la diferencia.

**Límite en el número de registros devueltos**

A menudo hay dos límites en el número de registros devueltos por consulta.

* Límite del cliente (definido, por ejemplo, en Debian/Ubuntu en `/etc/ldap/ldap.conf`)
* Límite del servidor: Si el límite del servidor es menor que el límite del cliente, este último es el límite efectivo.

!!! warning
    Si se alcanza el límite, el comportamiento opcional de GLPI para eliminar usuarios LDAP no funcionará. Además, GLPI mostrará un mensaje de advertencia durante la importación o sincronización.

Es posible evitar la limitación habilitando **Paginación de resultados** en la pestaña **Información avanzada** del directorio LDAP en GLPI. Esto permitirá que las consultas se dividan en consultas más pequeñas que estén por debajo del límite configurado.

* **Usar resultados paginados**: Sí / No
* **Tamaño de página**: seleccione un número para limitar la cantidad de resultados por página
* **Número máximo de resultados**: limite el número total de resultados a mostrar

!!! info
    En un directorio OpenLDAP, el límite predeterminado es 500, y en Active Directory, es 1000.

    En Active Directory, es posible modificar el valor **`MaxPageSize`** con los siguientes comandos (Esta modificación es global para todo el directorio):

    ```none
    C:> ntdsutil
    ntdsutil: ldap policies
    ldap policy: connections
      server connections: connect to server 192.168.1.1 (here some messages concerning connectivity are displayed)
    server connections : q
    ldap policy : show values (here we will see all values including MaxPageSize which is currently 1000)
    ldap policy : set maxpagesize to 5000
    ldap policy : commit changes
    ldap policy : q
    ntdsutil : q
    ```


* **Cómo se deben manejar los alias LDAP**: indique cómo debe comportarse GLPI cuando se encuentran alias. Por ejemplo: `uid=admin` apuntando a `uid=jean.dupont,ou=Users,dc=company,dc=com`.
  * **Nunca desreferenciado (predeterminado)**: GLPI ignora completamente los alias en las búsquedas.
  * **Siempre desreferenciado**: considera los alias como entradas reales.
  * **Desreferenciado durante la búsqueda pero no al localizar)**: solo sigue los alias que apuntan a otros objetos durante la búsqueda.
  * **Desreferenciado al localizar (no durante la búsqueda)**: solo sigue los alias en la base de búsqueda (el DN). Se puede usar cuando los alias existen en el mismo contenedor.
* **Nombre de dominio utilizado por la herramienta de inventario para vincular al usuario**:
* **TLS Certfile / TLS Keyfile**: especifique las rutas a los certificados si es necesario.
* **TLS Version**: Especifique la versión del protocolo TLS (de 1.0 a 1.3).
* **Timeout**: especifique el tiempo de espera para conectarse a su LDAP(S).

## Réplicas

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/N4izm61uQQJt62B7kQ50/replicats_LDAPS.png" alt=""><figcaption></figcaption></figure>

Si un directorio LDAP no es accesible, los usuarios proporcionados por él no podrán iniciar sesión en GLPI.

Para ayudar a evitar esta situación, se pueden declarar réplicas en GLPI. Estos son servidores LDAP que contienen los mismos datos que el servidor principal pero están disponibles en una dirección diferente.

Las réplicas solo se utilizan cuando se pierde la conexión con el servidor principal. Agregar réplicas en GLPI se hace ingresando un **Name** que se mostrará en GLPI, así como un **Server**, **Port** y **Timeout** en la pestaña **Replicas** del directorio LDAP.

Para habilitar LDAPS, prefije la entrada de su servidor con *ldaps\://* y cambie el puerto al puerto LDAPS de su directorio LDAP (predeterminado 636). No hay límite en el número de réplicas por directorio LDAP.

## Historial

La pestaña *Historial* permite ver todas las modificaciones realizadas en un elemento. La siguiente información sobre las modificaciones está disponible:

* ID de modificación.
* Fecha y hora de la modificación.
* Usuario que realizó la modificación. Si este campo no está completado, significa que la acción se realizó automáticamente (Ejemplo: actualización automática de inventario).
* Campo que se modificó.
* Descripción de la modificación realizada.

La descripción de la modificación representa la diferencia entre el valor anterior y el nuevo (Ejemplo con el campo ubicación: Cambio de Sede central a Oficina remota A) o la explicación de la acción realizada (Ejemplo: Desinstalación de software: "Gimp 2.0").

{% hint style="info" %} En el caso de listas desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.
{% endhint %}

### Todo

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto permite ver todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

[^1]: Protocolo ligero de acceso a directorios