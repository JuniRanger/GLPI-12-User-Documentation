> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/rules/authorizations-assignment-rules.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Reglas de asignación de autorizaciones

## Reglas de asignación de derechos de usuario

Las reglas de asignación de derechos de GLPI permiten automatizar la gestión de accesos y roles de los usuarios durante su conexión o sincronización con el directorio (LDAP / Active Directory, SCIM, etc.).

Principales beneficios:

* **Automatización del ciclo de vida**: Asignan instantáneamente el perfil correcto (por ejemplo, *Self-Service*, *Technician*, *Admin*) y la Entidad al primer inicio de sesión del usuario, eliminando la entrada manual.
* **Garantía de seguridad y cumplimiento**: Al aprovechar directamente los atributos o grupos de su directorio corporativo, garantizan que cada empleado tenga precisamente los derechos correspondientes a su rol.
* **Reducción de la carga administrativa**: Evitan que los administradores de GLPI tengan que gestionar los derechos caso por caso, al tiempo que aseguran actualizaciones automáticas de perfiles en caso de cambios de departamento o salidas.

!!! info
    El motor ejecuta todas las reglas y no se detiene tras la primera regla que se aplique al usuario. Por lo tanto, se pueden utilizar múltiples reglas para asignar diferentes permisos al mismo usuario. Un usuario con múltiples permisos puede, durante su sesión y según sus actividades, cambiar su perfil y su contexto de Entidad.

***

### Perfil predeterminado

Si se define un perfil predeterminado en la configuración de perfiles de GLPI, y si una regla de asignación de permisos no incluye una asignación de perfil, entonces se utiliza el perfil predeterminado al asignar un usuario a una Entidad.

Si no se define ningún perfil predeterminado, el usuario se importa sin permisos: no se le asigna ni una Entidad ni un perfil. Solo el perfil de superadministrador puede verlo en la Entidad raíz.

***

### Permisos basados en el servidor de correo

La información de correo IMAP se puede utilizar para asignar permisos automáticamente. El identificador IMAP (inicio de sesión del usuario) y la URL del servidor de correo se pueden utilizar como criterios. Los usuarios se pueden crear sobre la marcha durante su inicio de sesión. Sin embargo, no es posible realizar una importación masiva desde el servidor de correo.

#### Permisos basados en la URL del servidor de correo

Cuando se definen múltiples servidores de correo como fuentes de autenticación y la URL del servidor de correo es un criterio relevante, esta información se puede utilizar para definir permisos.

!!! info
    **Ejemplo**

    La autenticación utiliza los siguientes servidores IMAP: `imap.example.fr` y `imap.example.be`. Cada servidor se define como una fuente de autenticación. Esta información permite asignar el usuario a las Entidades `France` o `Belgium`. Para hacer esto, son necesarias dos reglas estáticas:

    * Regla para `Belgium`:
      * Criterio: IMAP es `imap.example.be`
      * Acciones: asignar la Entidad `Belgium`
    * Regla para `France`:
      * Criterio: IMAP/POP es `imap.example.fr`
        * Acciones: asignar la entidad `France`

#### Permisos basados en el identificador de correo

Cuando las direcciones de correo electrónico de los usuarios contienen múltiples nombres de dominio o información relevante para definir permisos, esta información se puede utilizar para definir permisos. También es posible asignar una entidad a un usuario utilizando el dominio de correo si es específico de una entidad. El dominio de correo utilizado por la entidad se define en la información avanzada de la entidad.

!!! info
    **Ejemplo**

    Los usuarios se autentican utilizando direcciones de correo electrónico con el siguiente formato: `user@example.fr` y `user@example.be`. No importa si se utiliza uno o más servidores de correo para la autenticación. Esta información se utiliza para asignar al usuario a la entidad `France` o `Belgium`. Para este propósito, serán necesarias dos reglas estáticas:

    * Regla para `Belgium`:
      * Criterio: Identificador IMAP/POP que termina en `example.be`
      * Acciones: asignar la entidad `Belgium`
    * Regla para `France`:
      * Criterio: Identificador IMAP/POP que termina en `example.fr`
      * Acciones: asignar la entidad `France`

#### Permisos basados en directorios LDAP

Un atributo LDAP de un usuario se puede utilizar como fuente para asignarle permisos dinámicamente mediante reglas de asignación de permisos. Existen muchas formas de utilizar un árbol LDAP para crear reglas de autorización para los usuarios, y la mejor solución depende del contexto de la implementación del directorio.

**Permisos basados en unidades organizativas de directorios LDAP**

Dado un directorio LDAP donde la organización de las sucursales (unidades organizativas) corresponde a la organización de las Entidades de GLPI. Cada unidad organizativa (`ou`) contiene usuarios, ya sea directamente o en una sub-sucursal. Cada una de estas sucursales se puede utilizar para establecer una regla para asignar un usuario a una Entidad. El caso de los usuarios que pertenecen a múltiples Entidades debe manejarse en otra parte. Este modelo es relevante cuando se puede asignar un Perfil predeterminado a la mayoría de los usuarios. La asignación de Perfiles no estándar debe manejarse en otra parte. La información del usuario enviada por el directorio es suficiente para crear las reglas de asignación en GLPI.

{% hint style="info" icon="vial" %}
**Ejemplo**

Considere un árbol LDAP de la siguiente forma:

```
dc=org
└── ou=countries
    ├── ou=france
    │   ├── ou=paris
    │   ├── ou=lyon
    │   └── ou=bordeaux
    └── ou=belgium
        └── ou=brussels
```

Cada una de las ramas está formalizada como en el siguiente ejemplo: `ou=lyon,ou=france,dc=example,dc=org`

En la configuración de cada Entidad, bajo la pestaña de información avanzada, indique la información LDAP que representa la Entidad (en este caso, el "nombre único" de la Entidad).

Por ejemplo, para la Entidad Lyon: información LDAP que representa la Entidad: `ou=lyon,ou=france,dc=example,dc=org`. Luego, defina la(s) regla(s) en *Administración > Reglas > Reglas de asignación de derechos de usuario*.

El usuario tiene dos opciones: un conjunto de reglas estáticas o una regla adaptativa.

* Regla estática: para cada Entidad, defina una regla de asignación de la siguiente forma:
  * Criterio: (LDAP)UniqueName termina en: `ou=lyon,ou=france,dc=example,dc=org`
  * Acciones: asignar la Entidad `lyon`
* Regla adaptativa: una sola regla basada en expresiones regulares es suficiente para definir la asignación a todas las Entidades:

  * Criterio: (LDAP)UniqueName coincide con la siguiente expresión regular: `/(ou=.*)/`
  * Acciones: asignar Entidad desde LDAP, valor de expresión regular: `#0`

  o incluso

  * Criterio: (LDAP)UniqueName coincide con la siguiente expresión regular: `/(ou=.*)/`
  * Acciones: asignar valor de expresión regular del nombre completo de la Entidad: Entidad raíz > `#0`

La ejecución de la regla recupera la unidad organizativa (`ou`) del *nombre único* del usuario. Luego la comparará con los valores del atributo "información LDAP que representa la Entidad" en la base de datos. Si una Entidad tiene el atributo cuyo valor coincide, entonces este atributo se utiliza como resultado de la regla.
{% endhint %}

{% hint style="success" icon="lightbulb-on" %}
El valor `#0` en la acción indica que se debe usar el primer resultado de la expresión regular. `#1` indica el segundo, y así sucesivamente. El botón **Test** en el formulario permite probar valores y ver el resultado obtenido.
{% endhint %}

#### Autorizaciones basadas en atributos de grupo o usuario en un directorio LDAP

En el directorio, cada usuario pertenece a un grupo correspondiente a un Perfil de GLPI y a un grupo correspondiente a una Entidad. Un usuario puede pertenecer a múltiples perfiles y múltiples entidades. Dependiendo de la configuración del directorio, la información sobre la pertenencia a grupos del usuario se puede encontrar en el objeto de usuario o en el objeto de grupo.

* En el primer caso, la información contenida en el objeto de usuario es suficiente para crear reglas de autorización: no es necesario importar los grupos del directorio a GLPI.
* En el segundo caso, la información contenida en el objeto de usuario no es suficiente, y es necesario recuperar la información de los grupos. Primero debe configurar los grupos LDAP y la vinculación automática de usuario-grupo.

!!! info
    esto no se limita a los atributos de tipo grupo, sino que se aplica a otros tipos de atributos almacenados en el directorio.

!!! info
    **Ejemplo**

    Considere un árbol LDAP estructurado de la siguiente manera:

    ```
    dc=org
    └── ou=example
        ├── ou=profil
        │   ├── cn=post-only
        │   ├── cn=tech
        │   ├── cn=admin
        │   └── cn=super-admin
        ├── ou=entité
        │   ├── ou=france
        │   │   ├── ou=paris
        │   │   └── ou=lyon
        └── ou=people
    ```

    En este ejemplo, los perfiles y las entidades se definen como grupos. Por ejemplo: `cn=post-only,ou=profil,dc=exemple,dc=org` o `cn=paris,ou=entité,dc=exemple,dc=org`

    No se requiere ninguna configuración de entidad específica.

    En *Administración > Reglas > Reglas de asignación de entidades y derechos*, defina las siguientes reglas:

    * para asignar un perfil a un usuario:
      * Criterio: El directorio de grupos LDAP es `post-only`
      * Acciones: Asignar perfil `post-only`
    * para asignar una entidad:
      * Criterio: El directorio de grupos LDAP es `paris`
      * Acciones: Asignar entidad *Ejemplo > Francia > París*

!!! warning
    El cálculo de las autorizaciones se realiza después de que se hayan ejecutado todas las reglas. En el ejemplo anterior, una regla asigna solo una entidad y la otra solo un perfil. La combinación de ambas define la autorización del usuario. De igual manera, si al usuario se le asignan 2 entidades mediante 2 reglas diferentes y solo un perfil, tendrá entonces 2 autorizaciones: una en cada entidad con el mismo perfil.

#### Uso de diferentes fuentes de autorización

Pueden ocurrir escenarios mixtos: las reglas pueden utilizar tanto la pertenencia a unidades organizativas para la asignación de entidades como la pertenencia a grupos para la asignación de perfiles.

!!! info
    Es posible agregar criterios LDAP adicionales haciendo clic en el *botón de suma* junto a la lista desplegable. Un criterio consta de un nombre (utilizado en la lista desplegable), un criterio (correspondiente al atributo en el directorio LDAP) y un comentario.

***

### Criterios disponibles

| Nombre                     | Descripción                                                                                                                                   | Clave              | Operador                                                                                                                                                                                                  |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Directorio LDAP           | Directorio LDAP configurado en GLPI                                                                                                             | `LDAP_SERVER`      | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `is under`, `is not under`              |
| E-mail                   | E-mail ingresado en el perfil del usuario                                                                                                            | `MAIL_EMAIL`       | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `is under`, `is not under`              |
| Grupo                    | Usuario presente en el grupo                                                                                                                     | `_groups_id`       | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regular expression does not match`, `exists`, `does not exist`, `is under`, `is not under` |
| Identificador               | Identificador de inicio de sesión de usuario                                                                                                                         | `LOGIN`            | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `is under`, `is not under`              |
| Servidor de correo              | Tipo de conexión a través de un servidor de correo configurado en GLPI                                                                                          | `MAIL_SERVER`      | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `is under`, `is not under`              |
| Tipo de autenticación      | Uno de los tipos de conexión presentes en GLPI (base de datos interna, autenticaciones externas, servidor de correo, etc.)                                  | `TYPE`             | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `is under`, `is not under`              |
| ID de usuario (AD)             | ID de usuario presente en LDAP                                                                                                                       | `samaccountname`   | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `is under`, `is not under`              |
| (LDAP) Memberof          | Miembro de un grupo LDAP                                                                                                                       | `memberof`         | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `is under`, `is not under`              |
| (LDAP) Title             | Título del usuario                                                                                                                                  | `title`            | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `is under`, `is not under`              |
| (LDAP) Nombre común       | Nombre del usuario en LDAP                                                                                                                           | `cn`               | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| (LDAP) Número de departamento | Número de departamento presente en LDAP                                                                                                             | `departmentnumber` | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| (LDAP) DistinguishedName | Alias presente en LDAP                                                                                                                         | `dn`               | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| (LDAP) Correo electrónico             | Correo electrónico presente en LDAP                                                                                                                         | `mail`             | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| (LDAP) Número de empleado     | Número de empleado del usuario                                                                                                                        | `employeenumber`   | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| Administrador (LDAP)           | Administrador del usuario declarado en LDAP                                                                                                               | `manager`          | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| Organización (LDAP)      | Organización ingresada en el registro LDAP del usuario                                                                                                | `o`                | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| (LDAP) Número de teléfono  | Número de teléfono del usuario presente en LDAP                                                                                                       | `phone`            | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| (LDAP) ID de usuario           | ID de usuario presente en LDAP                                                                                                                       | `uid`              | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| (SCIM)homePhone          | Número de teléfono presente en el registro de usuario del servidor SCIM                                                                                           | POR HACER               | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |
| Clase de objeto             | Asegúrese de que la regla de autorización se aplique únicamente al tipo de objeto de directorio LDAP correcto (ejemplo: `**user**`, `**group**`, `**computer**`, etc.) | `objectclass`      | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`                    |

### Acciones disponibles

| Nombre                         | Descripción | Clave                            | Operador |
| ---------------------------- | ----------- | -------------------------------- | -------- |
| Omitir reglas restantes      |             | `_stop_rules_processing`         | `assign` |
| Entidad                      |             | `entities_id`                    | `assign` |
| Entidad de información de LDAP |             | `_affect_entity_by_dn`           | `assign` |
| Entidad de TAG              |             | `_affect_entity_by_tag`          | `assign` |
| Entidad de dominio de correo electrónico     |             | `_affect_entity_by_domain`       | `assign` |
| Entidad a partir del nombre completo |             | `_affect_entity_by_completename` | `assign` |
| Perfil                     |             | `profiles_id`                    | `assign` |
| Recursivo                    |             | `is_recursive`                   | `assign` |
| Habilitado                     |             | `is_active`                      | `assign` |
| Ignorar importación            |             | `_ignore_user_import`            | `assign` |
| Entidad predeterminada         |             | `_entities_id_default`           | `assign` |
| Grupos                       |             | `specific_groups_id`             | `assign` |
| Grupo predeterminado         |             | `groups_id`                      | `assign` |
| Zona horaria                 |             | `timezone`                       | `assign` |
| Idioma                     |             | `language`                       | `assign` |
| Denegar inicio de sesión     |             | `_deny_login`                    | `assign` |