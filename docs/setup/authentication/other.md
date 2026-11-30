> Para el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/authentication/other.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Otros métodos de autenticación externa

La integración de GLPI y las fuentes de autenticación más allá de las internas, LDAP e IMAP se configura desde el menú **Configuración > Autenticación > Otros métodos de autenticación**.

### Servicio Central de Autenticación (CAS)

La configuración de un servidor CAS consta de la dirección del servidor y su puerto (predeterminado 443). Se puede especificar un directorio base si es necesario. El parámetro de dirección web de retorno permite redirigir al usuario a una página específica después de que cierre sesión en GLPI.

Una vez activada la autenticación CAS, cada autenticación se redirige automáticamente al servidor CAS. Para iniciar sesión en una cuenta interna o una autenticada mediante un método diferente, debe agregar `?noAUTO=1` a la URL de inicio de sesión.

Las extensiones php-curl o php-dom deben estar habilitadas para que funcione la autenticación CAS.

### Certificado x509

El atributo Email para la autenticación x509 indica a GLPI que busque el valor de este atributo en la variable de solicitud HTTP `SSL_CLIENT_S_DN` pasada por el sistema de autenticación.

Es posible restringir los valores aceptados para los campos O, OR y CN del certificado del cliente. Para especificar múltiples valores para cada campo, puede separar cada valor con el símbolo `$`.

### Otras autenticaciones automáticas

GLPI puede basarse en otros sistemas externos para autenticar usuarios, como:

* Autenticación básica de Apache
* Autenticación de dominio de Windows
* Autenticación proveniente de un servidor de autenticación como LemonLDAP::NG, Shibboleth, etc.

Cuando el usuario desea acceder a GLPI, GLPI verifica la presencia de una variable del servidor que almacena el nombre de inicio de sesión/usuario. Si la variable está presente, se permite la autenticación. Podemos mapear los datos transmitidos por el sistema de autenticación con los campos de la cuenta de usuario de GLPI (nombre, apellido, correo electrónico, idioma...). Para finalizar, se realizan los controles de autorización. Una opción permite eliminar el dominio del nombre de inicio de sesión del usuario (Ej.: <testuser@example.com> > testuser).

La lista de nombres de variables posibles es configurable, aunque los más comunes ya son proporcionados por GLPI. Consulte Configuración de encabezados.

### Autenticación SSO en GLPI a través de un servidor web

En una arquitectura de inicio de sesión único (SSO) a través del servidor web, no es GLPI quien realiza la verificación de identidad, sino el servidor web anterior.

Ejemplo: si utiliza la autenticación de Windows (Kerberos/NTLM) con Apache y el módulo `mod_auth_gssapi`, Apache se comunica directamente con el controlador de dominio de Active Directory.

Una vez que el usuario está autenticado (por ejemplo, "John Smith"), Apache transmite esta información a GLPI a través de una variable del servidor. GLPI luego simplemente recupera el ID del usuario sin gestionar la autenticación en sí.

### Variables de autenticación utilizadas por GLPI

GLPI recupera el ID del usuario desde variables establecidas localmente por el servidor web después de una autenticación exitosa. Aquí están las compatibles:

!!! danger
    **Advertencia de seguridad**

    Nunca utilice variables transmitidas a través de encabezados HTTP (`HTTP_REMOTE_USER`, `HTTP_AUTH_USER` o cualquier variable con prefijo `HTTP_`), ni `PHP_AUTH_USER`. Su valor puede ser falsificado por el cliente, permitiendo que cualquiera inicie sesión en GLPI bajo cualquier identidad sin autenticación.

    Solo utilice variables establecidas localmente por el servidor web después de una autenticación exitosa.

#### 1. REMOTE\_USER

* Origen: estándar de la industria (Apache, IIS, Nginx).
* Descripción: la variable más utilizada y segura para SSO. Es poblada por el servidor web después de una autenticación exitosa (Kerberos, NTLM o LDAP).
* Recomendación: para la autenticación integrada de Windows, siempre use `REMOTE_USER`.

#### 2. REDIRECT\_REMOTE\_USER

* Origen: servidor Apache con mod\_rewrite.
* Descripción: variable de respaldo técnica. Durante una redirección interna a través de .htaccess, Apache puede anteponer `REMOTE_USER` con `REDIRECT_`.
* Caso de uso: si la autenticación funciona en la página de inicio pero no en algunas subpáginas, use esta variable.

#### 3. USERNAME

* Origen: entorno del sistema (principalmente Windows/IIS).
* Descripción: esta variable proviene del entorno del proceso que ejecuta PHP. Solo es relevante cuando el servidor web pasa la sesión del usuario autenticado al proceso PHP.

!!! warning
    **Antes de usar USERNAME, verifique que:**

    * el valor coincida con el inicio de sesión del usuario autenticado por el servidor web, y no con la cuenta de servicio que ejecuta PHP o el servidor web (p. ej. `IUSR`, `SYSTEM`, `www-data`). De lo contrario, todos los visitantes iniciarían sesión bajo la misma identidad;
    * una solicitud no autenticada no devuelva ningún valor para esta variable;
    * ninguna cuenta de GLPI coincida con el nombre de una cuenta de servicio;
    * `REMOTE_USER` no pueda usarse en su lugar, ya que sigue siendo la opción recomendada.