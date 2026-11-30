[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/api/api.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
<a href="https://github.com/glpi-project/glpi/blob/main/apirest.md" class="button secondary">API REST (V1)

Versión anterior de la API

Enlace a la documentación

</a>Documentación API Rest
# 

***

### Glosario

**Punto final** :\
Recurso disponible a través de la API. El punto final es la URL donde se puede acceder a su API mediante una aplicación cliente.

**Método** :\
Verbos HTTP para indicar la acción deseada que se debe realizar sobre el recurso identificado. Ver: <https://en.wikipedia.org/wiki/Hypertext\\_Transfer\\_Protocol#Request\\_methods>

**tipo** :\
De tipo GLPI, podría ser un activo, un objeto de ITIL o un objeto de configuración, etc. Este tipo debe ser una clase que herede de la clase GLPI de CommonDTBM.

**opción de búsqueda** :\
Un identificador de columna (entero) de un tipo de elemento (por ejemplo, 1 -> id, 2 -> nombre, ...). Consulte el punto final List searchOptions.

**Carga JSON** :\
contenido de la solicitud HTTP en formato JSON (cuerpo de la solicitud HTTP)

**Cadena de consulta** :\
Parámetros de URL

**Token de usuario** :\
Se utiliza en el proceso de inicio de sesión en lugar de la combinación de nombre de usuario y contraseña. Representa al usuario mediante una cadena. Puede encontrar el token de usuario en las pestañas de configuración de los usuarios.

**Token de sesión** :\
Una cadena que describe una sesión válida en glpi. Excepto el punto final `initSession`, que proporciona este token, los demás requieren que se utilice esta cadena.

**Token de aplicación** :\
Una forma opcional de filtrar el acceso a la API. Al realizar una llamada a la API, intentará encontrar un cliente de API que coincida con su dirección IP y el token de la aplicación (si se proporciona). Puede definir un cliente de API con un token de aplicación en la configuración general para cada una de sus aplicaciones externas para identificarlos (cada cliente de API tiene su propio historial).

### Importante

* Siempre debe proporcionar un encabezado Content-Type en sus llamadas HTTP. Actualmente, la API admite:
  * application/json
  * multipart/form-data (para la carga de archivos, consulte el punto final Add item(s))
* Las solicitudes GET deben tener un cuerpo vacío. Debe pasar todos los parámetros a través de la URL. No hacerlo provocará una respuesta HTTP 400.
* Por defecto, las sesiones utilizadas en esta API son de solo lectura. Solo algunos métodos tienen acceso de escritura a la sesión:

  * iniciar sesión
  * terminar sesión
  * activos activos
  * cambiarPerfilActivo

  Podrías pasar un parámetro adicional "session"_establecer=verdadero" para evitar este comportamiento predeterminado. Este modo de solo lectura permite utilizar esta API con llamadas paralelas. En modo de escritura, las sesiones están bloqueadas y su cliente debe esperar a que finalice una llamada antes de que pueda ejecutarse la siguiente.
* Puede filtrar el acceso a la API habilitando los siguientes parámetros en la configuración general de GLPI (pestaña API):
  * Rango de IPv4
  * Dirección IPv6
  * *Token de la aplicación* parámetro: si no está vacío, debe pasar este parámetro en todas sus llamadas a la API.
* Los tokens de sesión y de aplicación podrían proporcionarse en la cadena de consulta en lugar de los parámetros de encabezado.

### Iniciar sesión

* **URL**: apirest.php/initSession/
* **Descripción**Solicitar un token de sesión para utilizar otros puntos finales de la API.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
[una pareja ](inicio de sesiónhttps://en.wikipedia.org/wiki/Basic_access_authentication & )contraseña  * : 2 parámetros para iniciar sesión con autenticación de usuario. Deberías pasar estos 2 parámetros en *http autenticación básica***. Consiste en una cadena Base64 con el nombre de usuario y la contraseña separados por ":". Un encabezado de autorización válido es:* "Autorización: Basic base64({nombre de usuario}:{contraseña})"

    > **O**
  * un *usuario_token* definido en Preferencias del usuario (ver 'Clave de acceso remoto'). Deberías pasar este parámetro en el encabezado HTTP de 'Autorización'. Un encabezado de 'Autorización' válido es:* "Autorización: usuario"_token q56hqkniwot8wntb3z1qarka5atf365taaa2uyjrn"
* **Parámetros**: (cadena de consulta)
  * *obtener_completo_sesión* (por defecto: falso): Obtener la sesión completa, útil si desea iniciar sesión y acceder a los datos de la sesión en una única solicitud.
* **Devoluciones**:
  * 200 (OK) con *sesión_token* string.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 401 (NO AUTORIZADO)

Ejemplos de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Authorization: Basic Z2xwaTpnbHBp" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/initSession'

< 200 OK
< {
   "session_token": "83af7e620c83a50a18d3eac2f6ed05a3ca0bea62"
}

$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Authorization: user_token q56hqkniwot8wntb3z1qarka5atf365taaa2uyjrn" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/initSession?get_full_session=true'

< 200 OK
< {
   "session_token": "83af7e620c83a50a18d3eac2f6ed05a3ca0bea62",
   "session": {
      'glpi_plugins': ...,
      'glpicookietest': ...,
      'glpicsrftokens': ...,
      ...
   }
}
```

### Cerrar sesión

* **URL**: apirest.php/killSession/
* **Descripción**Destruir una sesión identificada por un token de sesión.
* **Método**: GET
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Devoluciones**:
  * 200 (OK).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/killSession'

< 200 OK
```

### Contraseña olvidada

Este punto final permite solicitar la recuperación de la contraseña y restablecerla. Este punto final funciona bajo las siguientes condiciones:

* GLPI tiene las notificaciones activadas
* La dirección de correo electrónico del usuario pertenece a una cuenta de usuario.

Solicitud de restablecimiento de contraseña:

* **URL**: apirest.php/recuperarContraseña/
* **Descripción**Envía una notificación al usuario para que restablezca su contraseña
* **Método**: PUT o PATCH
* **Parámetros**: (Carga JSON)
  * *correo electrónico*: dirección de correo electrónico del usuario para recuperarla. Obligatorio.
* **Devoluciones**:
  * 200 (OK).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

```bash
$ curl -X PUT \
-H 'Content-Type: application/json' \
-d '{"email": "user@domain.com"}' \
'http://path/to/glpi/apirest.php/lostPassword'

< 200 OK
```

Restablecer contraseña:

* **URL**: apirest.php/recuperarContraseña/
* **Descripción**Envía una notificación al usuario para que restablezca su contraseña
* **Método**: PUT o PATCH
* **Parámetros**: (Carga JSON)
  * *correo electrónico*: dirección de correo electrónico del usuario para recuperarla. Obligatorio.
  * *contraseña_olvidar_token*: restablecer token
  * *contraseña*: la nueva contraseña para el usuario
* **Devoluciones**:
  * 200 (OK).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

```bash
$ curl -X PUT \
-H 'Content-Type: application/json' \
-d '{"email": "user@domain.com", \
     "password_forget_token": "b0a4cfe81448299ebed57442f4f21929c80ebee5" \
     "password": "NewPassword" \
    }' \
'http://path/to/glpi/apirest.php/lostPassword'

< 200 OK
```

### Obtener mis perfiles

* **URL**: apirest.php/getMyProfiles/
* **Descripción**: Devuelve todos los perfiles asociados al usuario autenticado.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Devoluciones**:
  * 200 (OK) con un array que contiene todos los perfiles.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getMyProfiles'

< 200 OK
< {
   'myprofiles': [
      {
         'id': 1
         'name': "Super-admin",
         'entities': [
            ...
         ],
         ...
      },
      ....
   ]
```

### Obtener perfil activo

* **URL**: apirest.php/getActiveProfile/
* **Descripción**: Devuelve el perfil activo actual.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Devoluciones**:
  * 200 (OK) con un array que representa el perfil actual.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getActiveProfile'

< 200 OK
< {
      'name': "Super-admin",
      'entities': [
         ...
      ]
   }
```

### Activar perfil

* **URL**: apirest.php/cambiarPerfilActivo/
* **Descripción**: Cambiar el perfil activo por los perfiles._id uno. Consulte el punto final getMyProfiles para ver los posibles perfiles.
* **Método**: POST
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (Carga JSON)
  * *perfiles_id*: (predeterminado 'todos') ID del nuevo perfil activo. Obligatorio.
* **Devoluciones**:
  * 200 (OK).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 404 (No encontrado) con un mensaje que indica un error, por ejemplo, si el perfil no existe o no es utilizable.

Ejemplo de uso (CURL):

```bash
$ curl -X POST \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"profiles_id": 4}' \
'http://path/to/glpi/apirest.php/changeActiveProfile'

< 200 OK
```

### Obtener mis entidades

* **URL**: apirest.php/getMyEntities/
* **Descripción**: Devolver todas las entidades posibles del usuario actualmente autenticado (y del perfil activo actual).
* **Método**: GET
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
  * *es_recursivo* (por defecto: falso): También mostrar las subentidades de la entidad activa. Opcional
* **Devoluciones**:
  * 200 (OK) con un array que contiene todas las entidades (con ID y nombre).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getMyEntities'

< 200 OK
< {
   'myentities': [
     {
       'id':   71
       'name': "my_entity"
     },
   ....
   ]
  }
```

### Obtener entidades activas

* **URL**: apirest.php/obtenerActivas
* **Descripción**: Devolver las entidades activas del usuario actualmente autenticado.
* **Método**: GET
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Devoluciones**:
  * 200 (OK) con un array con 3 claves:
    * *activo_entidad*: entidad actual.
    * *activo_entidad_recursivo*: booleano, si vemos hijos de esta entidad.
    * *activo_entidades*: array de todas las entidades activas (activas)_entidad y sus descendientes).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getActiveEntities'

< 200 OK
< {
   'active_entity': {
      'id': 1,
      'active_entity_recursive': true,
      'active_entities': [
        {"id":1},
        {"id":71},...
      ]
   }
}
```

### Activar entidades

* **URL**: apirest.php/cambiarEntidadesactivas/
* **Descripción**: Cambiar la entidad activa a las entidades_id uno. Consulte el punto final getMyEntities para obtener posibles entidades.
* **Método**: POST
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (Carga JSON)
  * *entidades_id*: (predeterminado 'todos') ID de la nueva entidad activa ("todos" => cargar todas las entidades posibles). Opcional.
  * *es_recursivo*: (predeterminado: falso) También mostrar las subentidades de la entidad activa. Opcional.
* **Devoluciones**:
  * 200 (OK).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

Ejemplo de uso (CURL):

```bash
$ curl -X POST \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"entities_id": 1, "is_recursive": true}' \
'http://path/to/glpi/apirest.php/changeActiveEntities'

< 200 OK
```

### Obtenga la sesión completa

* **URL**: apirest.php/getFullSession/
* **Descripción**: Devuelve la versión actual de PHP_SESIÓN.
* **Método**: GET
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Devoluciones**:
  * 200 (OK) con un array que representa la sesión de PHP.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getFullSession'

< 200 OK
< {
      'session': {
         'glpi_plugins': ...,
         'glpicookietest': ...,
         'glpicsrftokens': ...,
         ...
      }
   }
```

### Obtener la configuración de GLPI

* **URL**: apirest.php/getGlpiConfig/
* **Descripción**: Retornar el valor actual de $CFG_GLPI.
* **Método**: GET
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Devoluciones**:
  * 200 (OK) con un array que representa la variable global de PHP $CFG._GLPI.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getGlpiConfig'

< 200 OK
< {
      'cfg_glpi': {
         'languages': ...,
         'glpitables': ...,
         'unicity_types':...,
         ...
      }
   }
```

### Obtener un artículo

* **URL**: apirest.php/:tipo_de_elemento/:id
* **Descripción**: Devuelve los campos de instancia del tipo de artículo identificados por el id.
* **Método**: GET
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
  * *id*: identificador único del tipo de artículo. Obligatorio.
  * *ampliar_menús desplegables* (por defecto: falso): mostrar el nombre en lugar del ID. Opcional.
  * *obtener_hateoas* (por defecto: true): Mostrar las relaciones del elemento en un atributo llamado "links". Opcional.
  * *obtener_sha1* (por defecto: falso): Obtener una firma SHA1 en lugar de la respuesta completa. Opcional.
  * *con_dispositivos*: Solo para \[Computadora, equipo de red, periférico, teléfono, impresora], recupera los componentes asociados. Opcional.
  * *con_discos*: Solo para computadora, recuperar los sistemas de archivos asociados. Opcional.
  * *con_software*: Solo para computadora, obtener las instalaciones del software asociado. Opcional.
  * *con_conexiones*: Solo para computadora, obtener las conexiones directas asociadas (como periféricos e impresoras). Opcional.
  * *con_puertos de red*: Recuperar todas las conexiones de red y la información avanzada. Opcional.
  * *con_infocoms*: Obtener información financiera y administrativa. Opcional.
  * *con_contratos*: Recuperar los contratos asociados. Opcional.
  * *con_documentos*: Recuperar documentos externos asociados. Opcional.
  * *con_tickets*: Recuperar los tickets de ITIL asociados. Opcional.
  * *con_problemas*: Recuperar los problemas relacionados de ITIL. Opcional.
  * *con_cambios*: Recuperar los cambios relacionados con ITIL. Opcional.
  * *con_notas*: Recuperar notas. Opcional.
  * *con_registros*: Recuperar información histórica. Opcional.
  * *añadir_claves_nombres*: Recuperar nombres amigables. Array que contiene uno o más valores de "fkey" y/o "id". Opcional.
* **Devoluciones**:
  * 200 (OK) con los datos del artículo (el encabezado "Last-Modified" debe contener la fecha de la última modificación del artículo).
  * 401 (NO AUTORIZADO).
  * 404 (NO ENCONTRADO).

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/Computer/71?expand_dropdowns=true'

< 200 OK
< {
    "id": 71,
    "entities_id": "Root Entity",
    "name": "adelaunay-ThinkPad-Edge-E320",
    "serial": "12345",
    "otherserial": "test2",
    "contact": "adelaunay",
    "contact_num": null,
    "users_id_tech": " ",
    "groups_id_tech": " ",
    "comment": "test222222qsdqsd",
    "date_mod": "2015-09-25 09:33:41",
    "autoupdatesystems_id": " ",
    "locations_id": "00:0e:08:3b:7d:04",
    "networks_id": " ",
    "computermodels_id": "1298A8G",
    "computertypes_id": "Notebook",
    "is_template": 0,
    "template_name": null,
    "manufacturers_id": "LENOVO",
    "is_deleted": 0,
    "is_dynamic": 1,
    "users_id": "adelaunay",
    "groups_id": " ",
    "states_id": "Production",
    "ticket_tco": "0.0000",
    "uuid": "",
    "date_creation": null,
    "links": [{
       "rel": "Entity",
       "href": "http://path/to/glpi/api/Entity/0"
    }, {
       "rel": "Location",
       "href": "http://path/to/glpi/api/Location/3"
    }, {
       "rel": "Domain",
       "href": "http://path/to/glpi/api/Domain/18"
    }, {
       "rel": "ComputerModel",
       "href": "http://path/to/glpi/api/ComputerModel/11"
    }, {
       "rel": "ComputerType",
       "href": "http://path/to/glpi/api/ComputerType/3"
    }, {
       "rel": "Manufacturer",
       "href": "http://path/to/glpi/api/Manufacturer/260"
    }, {
       "rel": "User",
       "href": "http://path/to/glpi/api/User/27"
    }, {
       "rel": "State",
       "href": "http://path/to/glpi/api/State/1"
    }]
}
```

Nota: Para descargar un documento, consulte "Descargar el archivo del documento".

### Obtener todos los elementos

* **URL**: apirest.php/:tipo_de_elemento/
* **Descripción**: Devolver una colección de filas del tipo de elemento.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
  * *ampliar_menús desplegables* (por defecto: falso): mostrar el nombre en lugar del ID. Opcional.
  * *obtener_hateoas* (por defecto: true): Mostrar la relación del elemento en un atributo de enlaces. Opcional.
  * *solo_id* (por defecto: falso): mantener solo las claves de identificación en los datos devueltos. Opcional.
  * *rango* (por defecto: 0-49): una cadena con un par de números para indicar el inicio y el final de la paginación, separados por un '-'. Por ejemplo: 150-199. Opcional.
  * *ordenar* (predeterminado 1): nombre del campo por el que ordenar. Opcional.
  * *orden* (predeterminado ASC): ASC - Orden ascendente / DESC Orden descendente. Opcional.
  * *búsqueda de texto* (valor predeterminado NULL): array de filtros para pasar en la consulta (con clave = campo y valor el texto de búsqueda)
  * *es_eliminado* (por defecto: falso): Devolver el elemento eliminado. Opcional.
  * *añadir_claves_nombres*: Recuperar nombres amigables. Array que contiene uno o más valores de clave foránea (fkey) y/o "id". Opcional.
  * *con_puertos de red*: Recuperar todas las conexiones de red y la información avanzada. Opcional.
* **Devoluciones**:

  * 200 (OK) con los datos de los elementos.
  * 206 (CONTENIDO PARCIAL) con datos de elementos definidos por rango.
  * 401 (NO AUTORIZADO).

  y estos encabezados:* *Content-Range* desplazamiento – límite / conteo* *Accept-Range* itemtype máximo

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/Computer/?expand_dropdowns=true'

< 206 OK
< Content-Range: 0-49/200
< Accept-Range: 990
< [
   {
      "id": 34,
      "entities_id": "Root Entity",
      "name": "glpi",
      "serial": "VMware-42 01 f4 65 27 59 a9 fb-11 bc cd b8 64 68 1f 4b",
      "otherserial": null,
      "contact": "teclib",
      "contact_num": null,
      "users_id_tech": "&nbsp;",
      "groups_id_tech": "&nbsp;",
      "comment": "x86_64/00-09-15 08:03:28",
      "date_mod": "2011-12-16 17:52:55",
      "autoupdatesystems_id": "FusionInventory",
      "locations_id": "&nbsp;",
      "networks_id": "&nbsp;",
      "computermodels_id": "VMware Virtual Platform",
      "computertypes_id": "Other",
      "is_template": 0,
      "template_name": null,
      "manufacturers_id": "VMware, Inc.",
      "is_deleted": 0,
      "is_dynamic": 1,
      "users_id": "&nbsp;",
      "groups_id": "&nbsp;",
      "states_id": "Production",
      "ticket_tco": "0.0000",
      "uuid": "4201F465-2759-A9FB-11BC-CDB864681F4B",
      "links": [{
         "rel": "Entity",
         "href": "http://path/to/glpi/api/Entity/0"
      }, {
         "rel": "AutoUpdateSystem",
         "href": "http://path/to/glpi/api/AutoUpdateSystem/1"
      }, {
         "rel": "Domain",
         "href": "http://path/to/glpi/api/Domain/12"
      }, {
         "rel": "ComputerModel",
         "href": "http://path/to/glpi/api/ComputerModel/1"
      }, {
         "rel": "ComputerType",
         "href": "http://path/to/glpi/api/ComputerType/2"
      }, {
         "rel": "Manufacturer",
         "href": "http://path/to/glpi/api/Manufacturer/1"
      }, {
         "rel": "State",
         "href": "http://path/to/glpi/api/State/1"
      }]
   },
   {
      "id": 35,
      "entities_id": "Root Entity",
      "name": "mavm1",
      "serial": "VMware-42 20 d3 04 ac 49 ed c8-ea 15 50 49 e1 40 0f 6c",
      "otherserial": null,
      "contact": "teclib",
      "contact_num": null,
      "users_id_tech": "&nbsp;",
      "groups_id_tech": "&nbsp;",
      "comment": "x86_64/01-01-04 19:50:40",
      "date_mod": "2012-05-24 06:43:35",
      ...
   }
]
```

### Obtener elementos secundarios

* **URL**: apirest.php/:tipo_de_elemento/:id/:sub_tipo
* **Descripción**: Devuelve una colección de filas del sub\_etiqueta itemtype para el elemento identificado.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
  * id: identificador único del tipo de elemento padre. Obligatorio.
  * *ampliar_menús desplegables* (por defecto: falso): mostrar el nombre en lugar del ID. Opcional.
  * *obtener_hateoas* (por defecto: true): Mostrar las relaciones del elemento en un atributo llamado "links". Opcional.
  * *solo_id* (por defecto: falso): mantener solo las claves de identificación en los datos devueltos. Opcional.
  * *rango* (por defecto: 0-49): una cadena con un par de números para indicar el inicio y el final de la paginación, separados por un carácter '-'. Por ejemplo: 150-199. Opcional.
  * *ordenar* (predeterminado 1): ID de la "opción de búsqueda" para ordenar. Opcional.
  * *orden* (predeterminado ASC): ASC - Orden ascendente / DESC Orden descendente. Opcional.
  * *añadir_claves_nombres*: Recuperar nombres amigables. Array que contiene uno o más valores de "fkey" y/o "id". Opcional.
* **Devoluciones**:

  * 200 (OK) con los datos de los elementos.
  * 401 (NO AUTORIZADO).

  y estos encabezados:* *Content-Range* desplazamiento – límite / conteo* *Accept-Range* itemtype máximo

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/User/2/Log'

< 200 OK
< Content-Range: 0-49/200
< Accept-Range: 990
< [
   {
      "id": 22117,
      "itemtype": "User",
      "items_id": 2,
      "itemtype_link": "Profile",
      "linked_action": 17,
      "user_name": "glpi (27)",
      "date_mod": "2015-10-13 10:00:59",
      "id_search_option": 0,
      "old_value": "",
      "new_value": "super-admin (4)"
   }, {
      "id": 22118,
      "itemtype": "User",
      "items_id": 2,
      "itemtype_link": "",
      "linked_action": 0,
      "user_name": "glpi (2)",
      "date_mod": "2015-10-13 10:01:22",
      "id_search_option": 80,
      "old_value": "Root entity (0)",
      "new_value": "Root entity > my entity (1)"
   }, {
      ...
   }
]
```

### Obtener varios artículos

* **URL**: apirest.php/getMultipleItems
* **Descripción**: Simular una llamada. Obtener un elemento para cada línea en la entrada. Por lo tanto, puede tener un ticket y un usuario en la misma consulta.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
  * *elementos*: elementos a recuperar. Obligatorio. Cada línea de este array debe contener dos claves:* itemtype* elementos_id
  * *ampliar_menús desplegables* (por defecto: falso): mostrar el nombre en lugar del ID. Opcional.
  * *obtener_hateoas* (por defecto: true): Mostrar las relaciones del elemento en un atributo llamado "links". Opcional.
  * *obtener_sha1* (por defecto: falso): Obtener una firma SHA1 en lugar de la respuesta completa. Opcional.
  * *con_dispositivos*: Solo para \[Computadora, equipo de red, periférico, teléfono, impresora], recupera los componentes asociados. Opcional.
  * *con_discos*: Solo para computadora, recuperar los sistemas de archivos asociados. Opcional.
  * *con_software*: Solo para computadora, obtener las instalaciones del software asociado. Opcional.
  * *con_conexiones*: Solo para computadora, obtener las conexiones directas asociadas (como periféricos e impresoras). Opcional.
  * *con_puertos de red*: Recuperar todas las conexiones de red y la información avanzada. Opcional.
  * *con_infocoms*: Obtener información financiera y administrativa. Opcional.
  * *con_contratos*: Recuperar los contratos asociados. Opcional.
  * *con_documentos*: Recuperar documentos externos asociados. Opcional.
  * *con_tickets*: Recuperar los tickets de ITIL asociados. Opcional.
  * *con_problemas*: Recuperar los problemas relacionados de ITIL. Opcional.
  * *con_cambios*: Recuperar los cambios relacionados con ITIL. Opcional.
  * *con_notas*: Recuperar notas. Opcional.
  * *con_registros*: Recuperar información histórica. Opcional.
  * *añadir_claves_nombres*: Recuperar nombres amigables. Array que contiene uno o más valores de "fkey" y/o "id". Opcional.
* **Devoluciones**:
  * 200 (OK) con los datos del artículo (el encabezado "Last-Modified" debe contener la fecha de la última modificación del artículo).
  * 401 (NO AUTORIZADO).
  * 404 (NO ENCONTRADO).

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"items": [{"itemtype": "User", "items_id": 2}, {"itemtype": "Entity", "items_id": 0}]}' \
'http://path/to/glpi/apirest.php/getMultipleItems?items\[0\]\[itemtype\]\=User&items\[0\]\[items_id\]\=2&items\[1\]\[itemtype\]\=Entity&items\[1\]\[items_id\]\=0'

< 200 OK
< Content-Range: 0-49/200
< Accept-Range: 990
< [{
   "id": 2,
   "name": "glpi",
   ...
}, {
   "id": 0,
   "name": "Root Entity",
   ...
}]
```

### Lista de opciones de búsqueda

* **URL**: apirest.php/listSearchOptions/:tipo_de_elemento
* **Descripción**Enumere las opciones de búsqueda del tipo de artículo proporcionado. Para utilizar con artículos de búsqueda.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
  * *crudo*: devolver searchoption sin limpiar (como se proporciona en el núcleo)
* **Devoluciones**:
  * 200 (OK) con todas las opciones de búsqueda del tipo de elemento especificado (formato: opción de búsqueda)_id: {opción}_contenido}).
  * 401 (NO AUTORIZADO).

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/listSearchOptions/Computer'
< 200 OK
< {
    "common": "Characteristics",

    1: {
      'name': 'Name'
      'table': 'glpi_computers'
      'field': 'name'
      'linkfield': 'name'
      'datatype': 'itemlink'
      'uid': 'Computer.name'
   },
   2: {
      'name': 'ID'
      'table': 'glpi_computers'
      'field': 'id'
      'linkfield': 'id'
      'datatype': 'number'
      'uid': 'Computer.id'
   },
   3: {
      'name': 'Location'
      'table': 'glpi_locations'
      'field': 'completename'
      'linkfield': 'locations_id'
      'datatype': 'dropdown'
      'uid': 'Computer.Location.completename'
   },
   ...
}
```

### Buscar elementos

* **URL**: apirest.php/search/:tipo_de_elemento/
* **Descripción**: Exponer el motor de búsqueda de GLPI y combinar criterios para obtener una lista de elementos de un tipo de artículo específico.

  > Nota: puede utilizar el tipo de artículo 'AllAssets' para obtener una combinación de todos los tipos de activos.
* **Método**: GET
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
`meta=true`  * criterios*: un array de objetos de criterio para filtrar la búsqueda. Opcional. * para pasar un criterio de búsqueda de otro tipo de elemento (criterios). Cada objeto de criterio debe proporcionar al menos:

    * *enlace*: (opcional para el primer elemento) operador lógico en \[AND, OR, AND NOT, OR NOT].

    Y también puede pasar una opción de búsqueda directa:

    * *campo*: id de la opción de búsqueda.
    * *meta*: booleano, ¿es este criterio un criterio de nivel superior?
    * *tipo*: para meta=true, especificar el itemtype a utilizar.
    * *tipo de búsqueda*: tipo de búsqueda en \[contiene¹, es igual a², no es igual a², menor que, mayor que, inferior a, no inferior a].
    * *valor*: el valor para buscar.

    O una lista de nodos secundarios con la clave:

    `` *criterios*: criterios anidados dentro de este criterio.

    Ejemplo:

    *`json
    ...
    "criterios":
       [
          {
             "campo":      1,
             "tipo_de_búsqueda": 'contiene',
             "valor":      ''
          }, {
             "enlace":       'Y',
             "campo":      31,
             "tipo_de_búsqueda": 'es igual a',
             "valor":      1
          }, {
             "enlace":       'Y',
             "meta":       verdadero,
             "tipo_de_elemento":   'Usuario',
             "campo":      1,
             "tipo_de_búsqueda": 'es igual a',
             "valor":      1
          }, {
             "enlace":       'Y',
             "criterios" : [
                {
                   "campo":      34,
                   "tipo_de_búsqueda": 'es igual a',
                   "valor":      1
                }, {
                   "enlace":       'O',
                   "campo":      35,
                   "tipo_de_búsqueda": 'es igual a',
                   "valor":      1
                }
             ]
          }
       ]
    ...
    ```
  * *criterios* (opcional): un array de objetos de criterio meta para filtrar la búsqueda. Opcional. Una búsqueda meta es un enlace con otro tipo de elemento (por ejemplo, "Ordenador con software"). **Obsoleto: Ahora, los criterios admiten la bandera "meta", por lo que debe utilizarla en lugar de la opción "metacriteria" directa.**

    Cada objeto de criterio debe proporcionar:* *enlace*: operador lógico en \[Y, O, Y NO, O NO]. Obligatorio.* *tipo*: segundo elemento para enlazar.* *campo*: id de la opción de búsqueda.* *tipo de búsqueda*: tipo de búsqueda en \[contiene¹, es igual a², no es igual a², menor que, mayor que, inferior a, no inferior a].* *valor*: el valor para buscar.

    Ejemplo:

    ```json
    ...
    "metacriteria":
       [
          {
             "link":       'AND',
             "itemtype":   'Monitor',
             "field":      2,
             "searchtype": 'contains',
             "value":      ''
          }, {
             "link":       'AND',
             "itemtype":   'Monitor',
             "field":      3,
             "searchtype": 'contains',
             "value":      ''
           }
       ]
    ...
    ```
  * *ordenar* (predeterminado 1): ID de la opción de búsqueda para ordenar. Opcional.
  * *orden* (predeterminado ASC): ASC - Orden ascendente / DESC Orden descendente. Opcional.
  * *rango* (predeterminado 0-49): una cadena con un par de números para indicar el inicio y el final de la paginación, separados por un guion ('-'). Por ejemplo: 150-199. Opcional.
  * *pantalla forzada*: array de columnas para mostrar (valor predeterminado vacío = usar las preferencias de visualización y los criterios de búsqueda). Algunas columnas siempre estarán presentes (1: id, 2: nombre, 80: Entidad). Opcional.
  * *datos brutos* (por defecto: falso): un valor booleano para mostrar los datos brutos del motor de búsqueda de GLPI (como la consulta SQL, todas las opciones de búsqueda, etc)
<http://json.org/>  * coníndices* (por defecto: falso): un valor booleano para recuperar filas indexadas por el ID del elemento. Por defecto, esta opción está configurada en falso, ya que el orden de los objetos JSON (que se identifican por índice) no puede garantizarse (de * : Un objeto es un conjunto no ordenado de pares clave/valor. Por lo tanto, proporcionamos arreglos para garantizar filas ordenadas.
  * *uid_columnas* (por defecto: falso): un valor booleano para identificar las columnas utilizando el 'uniqid' de las opciones de búsqueda en lugar de un valor numérico (ver la lista de 'searchOptions' y el campo 'uid')
  * *indicar elementos* (por defecto: falso): un valor booleano para recuperar los datos con el HTML analizado desde el núcleo. Los nuevos datos se proporcionan en data\_clave de HTML
  * ¹ - *contiene* utilizará una búsqueda con comodines de forma predeterminada. Puede restringir esto al principio utilizando *^* carácter, y/o al final utilizando *$* carácter.
  * ² - *es igual a* y *no igual* están diseñados para usarse con menús desplegables. No se espera que esos operadores busquen un valor estrictamente igual (ver ¹ arriba).
* **Devoluciones**:
  * 200 (OK) con todos los datos de las filas en este formato:

    ```json
       {
           "totalcount": ":número de resultados"
       }
`_sin_"opciones de búsqueda",
           "rango": ":inicio-:fin",
           "datos": [
               {
                   "opciones de búsqueda"_"id": "valor",
                   ...
               },
               {
                ...
               }
           ],
           "rawdata": {
             ...
           }
       }
    ```
  * 206 (CONTENIDO PARCIAL) con datos de filas (la paginación no permite mostrar todas las filas).
  * 401 (NO AUTORIZADO).

    y estas cabeceras:

    * *Content-Range* desplazamiento – límite / conteo
    * *Accept-Range* itemtype max

Ejemplo de uso (CURL):

```bash
curl -g -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/search/Monitor?\
criteria\[0\]\[link\]\=AND\
\&criteria\[0\]\[itemtype\]\=Monitor\
\&criteria\[0\]\[field\]\=23\
\&criteria\[0\]\[searchtype\]\=contains\
\&criteria\[0\]\[value\]\=GSM\
\&criteria\[1\]\[link\]\=AND\
\&criteria\[1\]\[itemtype\]\=Monitor\
\&criteria\[1\]\[field\]\=1\
\&criteria\[1\]\[searchtype\]\=contains\
\&criteria\[1\]\[value\]\=W2\
\&range\=0-2\&&forcedisplay\[0\]\=1'

< 200 OK
< Content-Range: 0-2/2
< Accept-Range: 990
< {"totalcount":2,"count":2,"data":{"11":{"1":"W2242","80":"Root Entity","23":"GSM"},"7":{"1":"W2252","80":"Root Entity","23":"GSM"}}}%
```

### Añadir elemento(s)

* **URL**: apirest.php/:tipo_de_elemento/
* **Descripción**: Agregar un objeto (o varios objetos) en GLPI.
* **Método**: POST
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (Carga JSON)

  * *entrada*: un objeto con campos de itemtype para insertar. Puede agregar varios elementos en una sola acción pasando un array de objetos. Obligatorio.

  **Importante:** En caso de contenido 'multipart/data'_tipo (también conocido como carga de archivos), debe insertar sus parámetros en un parámetro llamado 'uploadManifest'. Estos datos serializados deben ser una cadena JSON.
* **Devoluciones**:
  * 201 (OK) con el ID de los elementos añadidos.
  * 207 (Estado múltiple) con el ID de los elementos añadidos y los errores.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 401 (NO AUTORIZADO).
  * Además, se puede proporcionar un encabezado adicional en caso de éxito de la creación:
    * Ubicación al agregar un solo elemento.
    * Enlace para la adición masiva.

Ejemplos de uso (CURL):

```bash
$ curl -X POST \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"input": {"name": "My single computer", "serial": "12345"}}' \
'http://path/to/glpi/apirest.php/Computer/'

< 201 OK
< Location: http://path/to/glpi/api/Computer/15
< {"id": 15}


$ curl -X POST \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"input": [{"name": "My first computer", "serial": "12345"}, {"name": "My 2nd computer", "serial": "67890"}, {"name": "My 3rd computer", "serial": "qsd12sd"}]}' \
'http://path/to/glpi/apirest.php/Computer/'

< 207 OK
< Link: http://path/to/glpi/api/Computer/8,http://path/to/glpi/api/Computer/9
< [ {"id":8, "message": ""}, {"id":false, "message": "You don't have permission to perform this action."}, {"id":9, "message": ""} ]

```

Nota: Para subir un documento, consulte "Subir un archivo de documento".

### Actualizar elemento(s)

* **URL**: apirest.php/:tipo_de_elemento/:id
* **Descripción**Actualizar un objeto (o varios objetos) que ya existen en GLPI.
* **Método**: PUT o PATCH
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (Carga JSON)
  * *id*: el identificador único del tipo de artículo que se pasa en la URL. **podría omitir** este parámetro pasando el valor a través del payload de entrada.
  * *entrada*: Array de objetos con campos de itemtype que deben actualizarse. Obligatorio. **podría proporcionar** en cada objeto, una clave llamada 'id' para identificar el/los elemento(s) que se van a actualizar.
* **Devoluciones**:
  * 200 (OK) con estado de actualización para cada elemento.
  * 207 (Estado múltiple) con el ID de los elementos añadidos y los errores.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 401 (NO AUTORIZADO).

Ejemplo de uso (CURL):

```bash
$ curl -X PUT \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"input": {"otherserial": "xcvbn"}}' \
'http://path/to/glpi/apirest.php/Computer/10'

< 200 OK
[{"10":true, "message": ""}]


$ curl -X PUT \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"input": {"id": 11,  "otherserial": "abcde"}}' \
'http://path/to/glpi/apirest.php/Computer/'

< 200 OK
[{"11":true, "message": ""}]


$ curl -X PUT \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"input": [{"id": 16,  "otherserial": "abcde"}, {"id": 17,  "otherserial": "fghij"}]}' \
'http://path/to/glpi/apirest.php/Computer/'

< 207 OK
[{"8":true, "message": ""},{"2":false, "message": "Item not found"}]
```

### Eliminar elemento(s)

* **URL**: apirest.php/:tipo_de_elemento/:id
* **Descripción**: Eliminar un objeto que existe en GLPI.
* **Método**: ELIMINAR
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)

  * *id*: identificador único del tipo de artículo pasado en la URL. **podría omitir** este parámetro pasando el valor a través del payload de entrada. O
  * *entrada* Lista de IDs que deben ser eliminados. Este parámetro se pasa a través del payload.

El parámetro "id" tiene prioridad sobre el payload de entrada.

  * *fuerza_eliminar* (por defecto: falso): booleano, si el tipo de elemento tiene una papelera, se puede forzar la eliminación definitiva. Opcional.
  * *historia* (por defecto: verdadero): booleano, establecido en falso para deshabilitar el registro de eliminaciones en el historial global. Opcional.
* **Devoluciones**:
  * 200 (OK) *en caso de múltiples eliminaciones*.
  * 204 (Sin contenido) *en caso de eliminación individual*.
  * 207 (Estado múltiple) con identificadores de elementos eliminados y errores.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 401 (NO AUTORIZADO).

Ejemplo de uso (CURL):

```bash
$ curl -X DELETE \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/Computer/16?force_purge=true'

< 200 OK
[{"16":true, "message": ""}]

$ curl -X DELETE \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"input": {"id": 11}, "force_purge": true}' \
'http://path/to/glpi/apirest.php/Computer/'

< 200 OK
[{"11":true, "message": ""}]


$ curl -X DELETE \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"input": [{"id": 16}, {"id": 17}]}' \
'http://path/to/glpi/apirest.php/Computer/'

< 207 OK
[{"16":true, "message": ""},{"17":false, "message": "Item not found"}]
```

### Obtenga las acciones masivas disponibles para un tipo de artículo.

* **URL**: apirest.php/getMassiveActions/:tipo_de_elemento/
* **Descripción**Mostrar todas las acciones masivas disponibles para un tipo de artículo específico.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
  * *es_eliminado* (predeterminado: falso): Mostrar acciones específicas para los elementos en la papelera.
* **Devoluciones**:
  * 200 (OK).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 401 (NO AUTORIZADO).

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getMassiveActions/Computer'

< 200 OK
[
  {
    "key": "MassiveAction:update",
    "label": "Update"
  },
  {
    "key": "MassiveAction:clone",
    "label": "Clone"
  },
  {
    "key": "Infocom:activate",
    "label": "Enable the financial and administrative information"
  },
  {
    "key": "MassiveAction:delete",
    "label": "Put in trashbin"
  },
  {
    "key": "Appliance:add_item",
    "label": "Associate to an appliance"
  },
  {
    "key": "Item_OperatingSystem:update",
    "label": "Operating systems"
  },
  {
    "key": "Glpi\\Asset\\Asset_PeripheralAsset:add",
    "label": "Connect"
  },
  {
    "key": "Item_SoftwareVersion:add",
    "label": "Install"
  },
  {
    "key": "KnowbaseItem_Item:add",
    "label": "Link knowledgebase article"
  },
  {
    "key": "Document_Item:add",
    "label": "Add a document"
  },
  {
    "key": "Document_Item:remove",
    "label": "Remove a document"
  },
  {
    "key": "Contract_Item:add",
    "label": "Add a contract"
  },
  {
    "key": "Contract_Item:remove",
    "label": "Remove a contract"
  },
  {
    "key": "MassiveAction:amend_comment",
    "label": "Amend comment"
  },
  {
    "key": "MassiveAction:add_note",
    "label": "Add note"
  },
  {
    "key": "Lock:unlock",
    "label": "Unlock components"
  }
]

$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getMassiveActions/Computer?is_deleted=1'

< 200 OK
[
  {
    "key": "MassiveAction:purge_item_but_devices",
    "label": "Delete permanently but keep devices"
  },
  {
    "key": "MassiveAction:purge",
    "label": "Delete permanently and remove devices"
  },
  {
    "key": "MassiveAction:restore",
    "label": "Restore"
  },
  {
    "key": "Lock:unlock",
    "label": "Unlock components"
  }
]
```

### Obtener las acciones masivas disponibles para un elemento

* **URL**: apirest.php/getMassiveActions/:tipo_de_elemento/:id
* **Descripción**Mostrar las acciones masivas disponibles para un elemento específico.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
* **Devoluciones**:
  * 200 (OK).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 401 (NO AUTORIZADO).

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getMassiveActions/Computer/3'

< 200 OK
[
  {
    "key": "MassiveAction:update",
    "label": "Update"
  },
  {
    "key": "MassiveAction:clone",
    "label": "Clone"
  },
  {
    "key": "Infocom:activate",
    "label": "Enable the financial and administrative information"
  },
  {
    "key": "MassiveAction:delete",
    "label": "Put in trashbin"
  },
  {
    "key": "Appliance:add_item",
    "label": "Associate to an appliance"
  },
  {
    "key": "Item_OperatingSystem:update",
    "label": "Operating systems"
  },
  {
    "key": "Glpi\\Asset\\Asset_PeripheralAsset:add",
    "label": "Connect"
  },
  {
    "key": "Item_SoftwareVersion:add",
    "label": "Install"
  },
  {
    "key": "KnowbaseItem_Item:add",
    "label": "Link knowledgebase article"
  },
  {
    "key": "Document_Item:add",
    "label": "Add a document"
  },
  {
    "key": "Document_Item:remove",
    "label": "Remove a document"
  },
  {
    "key": "Contract_Item:add",
    "label": "Add a contract"
  },
  {
    "key": "Contract_Item:remove",
    "label": "Remove a contract"
  },
  {
    "key": "MassiveAction:amend_comment",
    "label": "Amend comment"
  },
  {
    "key": "MassiveAction:add_note",
    "label": "Add note"
  },
  {
    "key": "Lock:unlock",
    "label": "Unlock components"
  }
]


$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getMassiveActions/Computer/4'

< 200 OK
[
  {
    "key": "MassiveAction:purge_item_but_devices",
    "label": "Delete permanently but keep devices"
  },
  {
    "key": "MassiveAction:purge",
    "label": "Delete permanently and remove devices"
  },
  {
    "key": "MassiveAction:restore",
    "label": "Restore"
  },
  {
    "key": "Lock:unlock",
    "label": "Unlock components"
  }
]
```

### Obtén parámetros de acción masivos

* **URL**: apirest.php/getMassiveActionParameters/:tipoDeElemento/
* **Descripción**Mostrar los parámetros disponibles para una acción masiva específica.
  * Advertencia: punto final experimental, es posible que algunos parámetros requeridos estén ausentes en el contenido devuelto.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (cadena de consulta)
* **Devoluciones**:
  * 200 (OK).
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 401 (NO AUTORIZADO).

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getMassiveActionParameters/Computer/MassiveAction:add_note'

< 200 OK
[
  {
    "name": "add_note",
    "type": "text"
  }
]

$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/getMassiveActionParameters/Computer/Contract_Item:add'

< 200 OK
[
  {
    "name": "peer_contracts_id",
    "type": "dropdown"
  }
]
```

### Aplicar una acción masiva

* **URL**: apirest.php/applyMassiveAction/:tipoDeEntidad/
* **Descripción**Ejecutar la acción masiva proporcionada
* **Método**: POST
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Parámetros**: (carga JSON)
  * *ids* elementos sobre los que se debe ejecutar la acción. Obligatorio.
  * *parámetros de acción específicos* Algunas acciones requieren parámetros específicos para ejecutarse. Puede verificarlos a través del punto final 'getMassiveActionParameters'.
* **Devoluciones**:
  * 200 (OK) Todos los elementos fueron procesados.
  * 207 (Estado múltiple) No se procesaron todos los elementos con éxito.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 401 (NO AUTORIZADO).
  * 422 (Entidad no procesable) Todos los elementos no pudieron ser procesados.

Ejemplo de uso (CURL):

```bash
$ curl -X POST \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"ids": [2, 3],	"input": {"amendment": "newtext"}}'
'http://path/to/glpi/apirest.php/applyMassiveAction/Computer/MassiveAction:amend_comment'

< 200 OK
{
  "ok": 2,
  "ko": 0,
  "noright": 0,
  "messages": []
}
```

### Casos especiales

#### Cargar un archivo de documento

Consulte "Añadir elemento(s)" y las instrucciones específicas a continuación.

Para cargar un archivo, se requiere el uso del tipo de contenido 'multipart/data'._tipo. Los datos de entrada deben enviarse a través del parámetro 'uploadManifest' y deben estar en formato JSON.

Ejemplos de uso (CURL):

```bash
$ curl -X POST \
-H 'Content-Type: multipart/form-data' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-F 'uploadManifest={"input": {"name": "Uploaded document", "_filename" : ["file.txt"]}};type=application/json' \
-F 'filename[0]=@file.txt' \
'http://path/to/glpi/apirest.php/Document/'

< 201 OK
< Location: http://path/to/glpi/api/Document/1
< {"id": 1, "message": "Document move succeeded.", "upload_result": {...}}

```

#### Descargar un archivo de documento

* **URL**: apirest.php/Document/:id
* **Descripción**Descargar un documento.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
  * *Aceptar*: debe ser **application/octet-stream**. Este encabezado O el parámetro *alt* es obligatorio
* **Parámetros**: (cadena de consulta)

  * *id*: identificador único del tipo de artículo pasado en la URL. **podría omitir** este parámetro pasando el valor a través del payload de entrada.
  * *alt*: debe ser 'media'. Este parámetro o el encabezado **Aceptar** es obligatorio.

  El parámetro "id" tiene prioridad sobre la carga útil de entrada.
* **Devoluciones**:
  * 200 (OK) *en caso de múltiples eliminaciones*.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.
  * 401 (NO AUTORIZADO).

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-H "Accept: application/octet-stream" \
-d '{"input": {"id": 11}}' \
'http://path/to/glpi/apirest.php/Document/'

< 200 OK
```

El cuerpo de la respuesta contiene el archivo original adjunto al documento.

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
-d '{"input": {"id": 11}}' \
'http://path/to/glpi/apirest.php/Document/&alt=media'

< 200 OK
```

El cuerpo de la respuesta contiene el archivo original adjunto al documento.

#### Obtener la foto de perfil de un usuario

* **URL**: apirest.php/Usuario/:id/Imagen
* **Descripción**Obtener la foto de perfil de un usuario.
* **Método**: Obtener
* **Parámetros**: (Encabezados)
  * *Token de sesión*: variable de sesión proporcionada por el punto final initSession. Obligatorio.
  * *Token de la aplicación*: cadena de autorización proporcionada en la configuración de la API de GLPI. Opcional.
* **Devoluciones**:
  * 200 (OK) con la imagen original en el cuerpo de la solicitud.
  * 204 (Sin contenido) si la solicitud es correcta, pero el usuario especificado no tiene una imagen de perfil.
  * 400 (Solicitud inválida) con un mensaje que indica un error en el parámetro de entrada.

Ejemplo de uso (CURL):

```bash
$ curl -X GET \
-H 'Content-Type: application/json' \
-H "Session-Token: 83af7e620c83a50a18d3eac2f6ed05a3ca0bea62" \
-H "App-Token: f7g3csp8mgatg5ebc5elnazakw20i9fyev1qopya7" \
'http://path/to/glpi/apirest.php/User/2/Picture/'

< 200 OK
```

El cuerpo de la respuesta contiene la imagen original.

### Errores

#### ERROR_ÍTEM_NO_NO ENCONTRADO

El recurso deseado (itemtype-id) no se encontró en la base de datos de GLPI.

#### ERROR_MAL_ARRAY

El cuerpo de la solicitud HTTP debe ser un array de objetos.

#### ERROR_METODO_NO_PERMITIDO

Ha especificado un recurso inexistente o no permitido.

#### ERROR_Derecho_AUSENTE

El usuario actualmente registrado no tiene los permisos necesarios en su perfil para realizar la acción proporcionada. Modifique este perfil o elija uno nuevo para el usuario en la interfaz principal de GLPI.

#### ERROR_SESIÓN_TOKEN_INVÁLIDO

El token de sesión proporcionado en el encabezado es inválido. Debería volver a enviar una solicitud de inicio de sesión.

#### ERROR_SESIÓN_TOKEN_FALTA

No se proporciona el token de sesión en el encabezado de su solicitud HTTP.

#### ERROR_Aplicación_TOKEN_PARÁMETROS_AUSENTE

La API actual requiere un encabezado de "App-Token" para utilizar sus métodos.

#### ERROR_MAL_Aplicación_TOKEN_PARÁMETRO

Parece que el token de aplicación proporcionado no existe en la configuración de la API de GLPI.

#### ERROR_NO_ELIMINADO

Debe marcar el elemento para su eliminación antes de eliminarlo realmente.

#### ERROR_NO_PERMITIDO_IP

No podemos encontrar un cliente activo definido en la configuración para su IP. Vaya al menú de Configuración de GLPI > Configuración y pestaña API para verificar el acceso de la IP.

#### ERROR_INICIAR SESIÓN_PARÁMETROS_FALTANTE

Uno de estos parámetros está ausente:

* nombre de usuario y contraseña
* o usuario_token

#### ERROR_INICIAR SESIÓN_CONSIDERANDO_REQUISITOS_PERSONA CON DISCAPACIDAD

La configuración de GLPI impide el inicio de sesión con credenciales; debe iniciar sesión utilizando sus credenciales._utiliza el token en su lugar. Consulte la página de preferencias personal o acceda a la API de configuración en la interfaz principal de GLPI.

#### ERROR_GLPI_INICIAR SESIÓN_USUARIO_TOKEN

El usuario proporcionado_El token parece ser inválido. Verifique la página de preferencias en la interfaz principal de GLPI.

#### ERROR_GLPI_INICIAR SESIÓN

No podemos iniciar sesión en GLPI. Este error no está relacionado con la API, sino con el núcleo de GLPI. Verifique la administración de usuarios y los archivos de registro de GLPI (en la carpeta files/)._(directorio de registros).

#### ERROR_TIPO DE ÍTEM_NO_ENCONTRADO_NOR_COMMONDBTM

Solicitó un recurso inexistente (punto final). No es un recurso predefinido (initSession, getFullSession, etc.) ni un recurso de CommonDBTM de GLPI.

#### ERROR_SQL

Sospechamos de un error en SQL. Este error no está relacionado con la API, sino con el núcleo de GLPI. Consulte los archivos de registro de GLPI (en la carpeta files/_(directorio de registros).

#### ERROR_RANGO_SUPERAR_TOTAL

El parámetro "range" que proporcionó es superior al número total de datos disponibles.

#### ERROR_GLPI_AÑADIR

No podemos añadir el objeto a GLPI. Este error no está relacionado con la API, sino con el núcleo de GLPI. Consulte los archivos de registro de GLPI (en la carpeta files/_(directorio de registros).

#### ERROR_GLPI_PARCIAL_AÑADIR

Algunos de los objetos que intentó añadir están provocando un error. Tal vez falta un campo o permisos. Encontrará una serie de resultados con este error.

#### ERROR_GLPI_ACTUALIZAR

No podemos actualizar el objeto en GLPI. Este error no está relacionado con la API, sino con el núcleo de GLPI. Consulte los archivos de registro de GLPI (en la carpeta files/_(directorio de registros).

#### ERROR_GLPI_PARCIAL_ACTUALIZAR

Algunos de los objetos que intentó actualizar generan un error. Tal vez falte un campo o permisos. Con este error, encontrará una colección de resultados.

#### ERROR_GLPI_DELETE

No podemos eliminar el objeto en GLPI. Este error no está relacionado con la API, sino con el núcleo de GLPI. Consulte los archivos de registro de GLPI (en la carpeta files/_(directorio de registros).

#### ERROR_GLPI_PARCIAL_ELIMINAR

Algunos de los objetos que desea eliminar generan un error, posiblemente debido a la falta de un campo o permisos. Al encontrar este error, obtendrá una colección de resultados.

#### ERROR_ACCION MASIVA_CLAVE

Clave de acción masiva faltante o inválida. Ejecute el punto final "getMassiveActions" para ver las claves disponibles.

#### ERROR_ACCION MASIVA_NO_IDS

No se proporcionaron los IDs al intentar ejecutar una acción masiva.

#### ERROR_CAMPO_NO_ENCONTRADO

El campo especificado como clave para el parámetro searchText no existe. Este campo debe referirse a una columna en la tabla correspondiente al elemento en la consulta.

<http://path/to/glpi/apirest.php>ERROR#### DESCONOCIDO

Ha ocurrido un error desconocido. Esto puede deberse a una condición inesperada que ha encontrado el servidor o a un problema que no encaja en ninguna de las categorías de error predefinidas. Consulte los registros del servidor para obtener más detalles o póngase en contacto con el equipo de soporte.

### Configuración de los servidores

Por defecto, puede utilizar _ sin ninguna configuración adicional.

Encontrará a continuación algunos ejemplos para configurar su servidor web para redirigir [http://.../glpi/api/](http://../glpi/api/) URL al archivo apirest.php.

#### Apache Httpd

Proporcionamos en el archivo .htaccess raíz de GLPI un ejemplo para habilitar la reescritura de URL de la API.

Debe descomentar (eliminar el símbolo #) estas líneas:

```apacheconf
#<IfModule mod_rewrite.c>
#   RewriteEngine On
#   RewriteCond %{REQUEST_FILENAME} !-f
#   RewriteCond %{REQUEST_FILENAME} !-d
#   RewriteRule api/(.*)$ apirest.php/$1
#</IfModule>
```

Al habilitar la reescritura de URL, podrías utilizar la API con esta URL: <http://path/to/glpi/api/>. También es necesario habilitar el módulo de reescritura en Apache httpd y permitir que el archivo .htaccess de GLPI sobrescriba la configuración del servidor (ver la directiva AllowOverride).

**Nota para usuarios de apache+fpm:**

Es posible que tenga dificultades para pasar el encabezado de autorización en esta configuración. Tiene dos opciones:

`user_token`pasar `SetEnvIf Authorization "(.*)" HTTP_AUTHORIZATION=$1` o las credenciales (nombre de usuario/contraseña) en la consulta HTTP (como parámetros GET).
*  añadir env a su virtualhost: *.

#### Nginx

Este ejemplo de configuración se logró en Ubuntu con php7-fpm.

```nginx
server {
   listen 80 default_server;
   listen [::]:80 default_server;

   # change here to match your GLPI directory
   root /var/www/html/glpi/;

   index index.html index.htm index.nginx-debian.html index.php;

   server_name localhost;

   location / {
      try_files $uri $uri/ =404;
      autoindex on;
   }

   location /api {
      rewrite ^/api/(.*)$ /apirest.php/$1 last;
   }

   location ~ [^/]\.php(/|$) {
      fastcgi_pass unix:/run/php/php7.0-fpm.sock;

      # regex to split $uri to $fastcgi_script_name and $fastcgi_path
      fastcgi_split_path_info ^(.+\.php)(/.+)$;

      # Check that the PHP script exists before passing it
      try_files $fastcgi_script_name =404;

      # Bypass the fact that try_files resets $fastcgi_path_info
      # # see: http://trac.nginx.org/nginx/ticket/321
      set $path_info $fastcgi_path_info;
      fastcgi_param  PATH_INFO $path_info;

      fastcgi_param  PATH_TRANSLATED    $document_root$fastcgi_script_name;
      fastcgi_param  SCRIPT_FILENAME    $document_root$fastcgi_script_name;

      include fastcgi_params;

      # allow directory index
      fastcgi_index index.php;
   }
}

```


---