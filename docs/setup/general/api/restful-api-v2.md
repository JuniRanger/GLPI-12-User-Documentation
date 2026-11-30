[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/api/restful-api-v2.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# API RESTful (V2)

## Introducción

La API de GLPI es una API RESTful. Esta versión de la API se denomina "API de nivel superior". La API original ahora se denomina "API heredada", pero sigue estando disponible y, en algunos casos, permite una mayor funcionalidad a cambio de la facilidad de uso.

## Autenticación

La autenticación para la API se realiza completamente a través de OAuth2. Los siguientes tipos de concesión de OAuth2 están soportados:

* Contraseña: Autenticar con un ID de cliente, una clave y un nombre de usuario/contraseña. Este es el método recomendado para scripts automatizados.
* Código de autorización: Autenticación interactiva. Este es el método recomendado para aplicaciones dirigidas a usuarios.

Las autorizaciones que no requieren credenciales de usuario específicas no están actualmente soportadas, ya que no existe un sistema virtual de usuario y de ámbito implementado en este momento.

### Configuración del cliente

Los clientes deben registrarse con el servidor GLPI antes de poder utilizarse para la autenticación. Los clientes se utilizan para identificar la aplicación/usuario que está utilizando la API y pueden estar limitados a tipos de autorización específicos.

Para registrar un cliente, puede hacerlo desde Configuración > Clientes OAuth. Cuando se crea el cliente, se generará automáticamente un ID y un secreto de cliente.

### Ámbitos

`email``user`: Acceso a la dirección de correo electrónico predeterminada del usuario
*  *: Acceso a la información del usuario
`status``inventory`: Acceso a los puntos finales de estado (No aplica cuando se accede a través de los comandos de la CLI)
*  *: Acceso para enviar inventario desde el agente de GLPI utilizando las credenciales del cliente
`graphql``api`: Acceso al punto final de GraphQL
*  *: Acceso a la API (Todos los demás puntos finales no gestionados por su propio ámbito)

`/api.php/token`Solicitud de contraseña

Para autenticarse utilizando la solicitud de contraseña, deberá realizar una solicitud POST a ###  punto final con los siguientes parámetros en el cuerpo de la solicitud:

`grant_type``password`: * 
`client_id``client_secret`: El ID del cliente que está utilizando
*  *: El secreto del cliente del cliente que está utilizando
`username``password`: El nombre de usuario del usuario que está autenticando
*  *: La contraseña del usuario que está autenticando
`scope`* : El alcance de la solicitud. El cliente debe poder utilizar el alcance solicitado.

El punto final responderá (si tiene éxito) con un objeto JSON que contiene los siguientes campos:

`token_type``Bearer`: * 
[](: El número de segundos hasta que expire el token. Por defecto, está configurado en 1 hora, pero se puede controlar definiendo https://glpi-install.readthedocs.io/en/latest/install/index.html#files-and-directories-locations en tu ) archivo (Consulte la `expires_in`documentación de instalación`GLPI_OAUTH_ACCESS_TOKEN_EXPIRES``config/local_define.php`*  para obtener más información sobre la configuración de las constantes de configuración de GLPI.
`access_token`* : El token de acceso que se puede utilizar para autenticar futuras solicitudes.

Para las solicitudes de API, debe incluir el token de acceso en `Authorization` encabezado de la solicitud que incluya `Bearer` prefijo en el formato `Authorization: Bearer <access_token>`.

### Solicitud de código de autorización

Para autenticarse utilizando el flujo de autorización de código, deberá realizar una solicitud GET a `/api.php/authorize` punto final con los siguientes parámetros en la cadena de consulta:

`response_type` `code`: *
`client_id``scope`: El ID del cliente que está utilizando
*  *: El alcance de la solicitud. El cliente debe poder utilizar el alcance solicitado.

El punto final responderá con una redirección a la página de inicio de sesión de GLPI. Si tiene éxito, el usuario será redirigido de nuevo al cliente con un `code` parámetro en la cadena de consulta. Este código se puede utilizar para obtener un token de acceso mediante la realización de una solicitud POST a `/api.php/token` punto final con los siguientes parámetros en el cuerpo de la solicitud:

`grant_type``authorization_code`: * 
`client_id``client_secret`: El ID del cliente que está utilizando
*  *: El secreto del cliente del cliente que está utilizando
`code``/api.php/authorize`: El código devuelto por *  punto final

El punto final responderá (si tiene éxito) con un objeto JSON que contiene los siguientes campos:

`token_type``Bearer`: * 
[](: El número de segundos hasta que expire el token. Por defecto, está configurado en 1 hora, pero se puede controlar definiendo https://glpi-install.readthedocs.io/en/latest/install/index.html#files-and-directories-locations en tu ) archivo (Consulte la `expires_in`documentación de instalación`GLPI_OAUTH_ACCESS_TOKEN_EXPIRES``config/local_define.php`*  para obtener más información sobre la configuración de las constantes de configuración de GLPI.
`access_token``refresh_token`: El token de acceso que se puede utilizar para autenticar futuras solicitudes.
*  *: El token de actualización que se puede utilizar para obtener un nuevo token de acceso cuando el actual caduca.

`inventory`Autorización con credenciales del cliente

La autenticación con la autorización de credenciales del cliente solo está soportada para `filter` alcance. El acceso a otros recursos de la API requiere que un usuario real esté autenticado, lo cual no es posible con el método de autenticación mediante credenciales del cliente.

## Filtrado con RSQL

GLPI admite el filtrado utilizando el "Lenguaje de Consulta REST" (RSQL) en un ###  parámetro para ciertos puntos finales que devuelven colecciones de elementos. RSQL en sí es un superconjunto del "Lenguaje de consulta de elementos de feed" (FIQL). Permite una sintaxis intuitiva y fácil de usar para filtrar colecciones de elementos.

La sintaxis básica es la siguiente: `<field><operator><value>`. Para algunos operadores, no hay valor, por lo que la sintaxis es simplemente `<field><operator>`.

### Operadores

| Operador      | Descripción              | Ejemplo                |
| ------------- | ------------------------ | ---------------------- |
`==` `name==John`          | Igual a                 | |           |
`!=` `name!=John`          | No es igual a             | |           |
`=in=` `name=in=(John,Paul)`        | En                       | |  |
`=out=` `name=out=(John,Paul)`       | No                   | | |
`=lt=` `age=lt=18`        | Menos de                | |            |
`=le=` `age=le=18`        | Menor o igual a    | |            |
`=gt=` `age=gt=18`        | Mayor que             | |            |
`=ge=` `age=ge=18`        | Mayor o igual que | |            |
`=like=` `name=like=John`      | Como                     | |       |
`=ilike=` `name=ilike=John`     | Sin distinción entre mayúsculas y minúsculas, como    | |      |
`=isnull=` `name=isnull=`    | ¿Es nulo?                  | |         |
`=isnotnull=` `name=isnotnull=` | No es nulo              | |      |
`=empty=` `name=empty=`     | Está vacío                 | |          |
`=notempty=` `name=notempty=`  | No está vacío             | |       |

Los campos disponibles para filtrar dependen del punto final. Todo lo que devuelve el punto final puede filtrarse en el mismo formato exacto en que se devuelve del servidor. Por ejemplo, si un punto final devuelve una colección de elementos y cada elemento tiene un `emails` propiedad con un conjunto de direcciones de correo electrónico, cada una de las cuales contiene un `email` propiedad, puede filtrar utilizando `emails.email` como el nombre del campo en el filtro.

## Puntos finales

Para obtener documentación específica sobre cada punto final, consulte la documentación Swagger. `/api.php/doc`. También puede realizar una solicitud a `/api.php/doc` para obtener el documento JSON de Swagger sin procesar, si establece `Content-Type` encabezado a `application/json` o añadir `.json` hasta el final de la URL.

## GraphQL

La API de GLPI también está disponible a través de una capa GraphQL en `/api.php/GraphQL`. Al igual que todas las implementaciones de GraphQL que cumplen con los estándares, es auto-documentada y solo acepta solicitudes POST. Dado que es una capa de abstracción sobre la API REST, esto significa que cualquier esquema de objeto definido y disponible a través de la API REST también está disponible a través de GraphQL. Esto también significa que la autenticación es exactamente la misma que la del resto de la API. La única diferencia es que, en algunos casos, puede acceder a más propiedades a través de la API GraphQL. Por ejemplo, cuando solicita una lista de modelos de cartuchos (`CartridgeItem`) a través de la API REST, devuelve el `id`, `name`, y `comment` propiedades de los modelos de impresora asociados. Cuando solicita los datos para los modelos de cartuchos a través de GraphQL, esto desbloquea el acceso a todas las propiedades de `PrinterModal` Esquema. Esto puede reducir el número de solicitudes que deben realizarse a la API en algunos casos.

La implementación de GraphQL no incluye ningún mutador. Es de solo lectura.

La API de GraphQL admite los mismos parámetros que la API REST para filtrar, ordenar y paginar.

Ejemplo básico:

```graphql
query {
    Ticket(limit: 1, filter: "name=ilike=test") {
        id
        name
        status {
            id
            name
        }
    }
}
```

Ejemplo de cruce entre esquemas:

```graphql
query {
    CartridgeItem {
        id
        name
         printer_models {
            name
            # the product number is not usually returned by the REST API, but is available in GraphQL since you can access the full PrinterModel schema here.
            product_number
        }
    }
}
```

Puede explorar los esquemas utilizando solicitudes GraphQL estándar, como:

```graphql
query {
    __schema {
        types {
            name
            description
            fields {
                description
                type {
                    name
                    description
                }
            }
        }
    }
}
```

Alternativamente, está disponible una interfaz de API REST para las declaraciones de tipo GraphQL sin procesar. `/api.php/GraphQL/Schema` utilizando una solicitud GET.

Como es habitual con GraphQL, DEBE especificar cada propiedad que desea que se devuelva.

Para obtener más información sobre GraphQL, consulte la [Documentación de GraphQL](https://graphql.org/learn/).

`v1`Versionamiento de la API

La API se versiona mediante la ruta del URL. Si no se especifica ninguna versión, se utilizará la versión más reciente. Si especifica `v2`, su solicitud será dirigida a la API antigua mientras `/api.php/v2/...` y posteriormente se dirigirá a la API de alto nivel. Ejemplo: ## 

`/api.php/v2/...`Estrategia de fijación de versiones

Cuando especifica una versión en la URL, la API utilizará las siguientes reglas para determinar qué versión utilizar:

`v2.1` Si solo se especifica una versión principal, se utilizará la última versión secundaria. Por ejemplo ###  puede utilizar * si es la última versión.
`/api.php/v2.1/...`Si se especifican una versión principal y una versión secundaria, se utilizará la última versión de parche. Por ejemplo `v2.1.3` puede utilizar *  si es la última versión.
`/api.php/v2.1.3/...`Si se especifican una versión principal, una versión secundaria y una versión de parche, se utilizará exactamente esa versión. Por ejemplo `v2.1.3` utilizará * En general, especificar solo la versión principal es suficiente y no debería afectar a su aplicación cuando se lancen nuevas versiones, siempre y cuando haya una versión compatible disponible.