[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/oauth-clients.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Clientes OAuth

## Introducción

GLPI 11 introduce una importante característica de autenticación OAuth 2.0 que revoluciona la forma en que las aplicaciones de terceros acceden a los datos de GLPI. Esta nueva funcionalidad permite una integración segura y moderna con el ecosistema de su organización. OAuth 2.0 es un protocolo de autorización moderno que permite que las aplicaciones de terceros accedan a los recursos de GLPI sin compartir sus contraseñas.

***

## ¿Por qué usarlo?

* **Mayor seguridad**: No compartir contraseñas
* **Control granular**Permisos específicos por aplicación
* **Integraciones modernas**: Compatible con aplicaciones móviles y web
* **Gestión centralizada**Revocación inmediata del acceso
* **Rastreo**: Seguimiento del acceso y el uso

***

## Requisitos previos

* **Administrador** perfil o derechos sobre **Clientes OAuth**
* Acceso a **Configuración** menú

***

## Crear un cliente OAuth

Paso 1: Navegar por la interfaz

* En el menú principal, haga clic **Configuración**
* Seleccionar **Clientes OAuth** desde el submenú
* En la página de Clientes OAuth, haga clic en **Añadir**

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/GE5oRZvWAqbTcGTLmvMv/add_oauth_clients.png" alt="" width="475"><figcaption><p>Añadir un nuevo cliente OAuth</p></figcaption></figure></div>

***

### Información básica

* **Nombre**Descripción del nombre del cliente
* **Comentario**Descripción del cliente (opcional)

***

### Seleccionar subvenciones

Elige el tipo de autenticación según tu aplicación

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/xAwv6isW0GdjzzHxEWQG/grant_permissions.png" alt=""><figcaption><p>Seleccione el tipo de identificación</p></figcaption></figure></div>

**Código de autorización:** La autenticación interactiva más segura para aplicaciones con usuarios. El usuario es redirigido a GLPI para autenticarse, y luego se devuelve a la aplicación con un código temporal que se intercambia por un token.

**Otorgar contraseña:** Autenticación directa con nombre de usuario y contraseña. La aplicación solicita directamente las credenciales del usuario y las envía a GLPI para obtener un token.

**Credenciales del cliente:** Autenticación entre máquinas sin intervención de un usuario humano. La aplicación se autentica únicamente utilizando sus propias credenciales (ID/secreto del cliente), sin que participe ningún usuario específico.

***

### Definir ámbitos (permisos)

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WAdCxDLEErCVRUWLyQEt/scope_permissions.png" alt=""><figcaption><p>Definir permisos</p></figcaption></figure></div>

* **API**: Acceso general a la API de GLPI
* **usuario**: Información del usuario autenticado
* **correo electrónico**: Dirección de correo electrónico del usuario
* **inventario**: Envío de inventarios
* **estado**: Estado del sistema
* **graphql**: Interfaz GraphQL

***

### **Guardar**

* Haz clic **Añadir** en la parte inferior del formulario
* El cliente OAuth se crea con identificadores únicos (ClientID y Client Secret).

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/kG7CmWHZcmdrtq3OGpoK/save_client_OAuth.png" alt=""><figcaption><p>Guarde el OAuth de su nuevo cliente</p></figcaption></figure>

***

## Configurar el cliente OAuth

### URI de redirección

* Edite su cliente OAuth
* **"URI de redirección autorizadas"** sección
* Añadir las URL de su aplicación

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Ts2lxANFKOWBksJtNf7y/uri_redirection.png" alt=""><figcaption></figcaption></figure>

### Restricciones de IP

* **"Restricciones de IP"** sección
* Añadir direcciones IP autorizadas

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/pymYZ4Rc3vwjqrTkVNZ1/ip_restriction.png" alt=""><figcaption><p>Añadir restricciones de IP</p></figcaption></figure></div>

***

## Utilizar el cliente OAuth con el agente

### Habilitar el inventario

* En el menú principal, haga clic **Administración**
* Seleccionar **Inventario** desde el submenú
* Verifique la "**Habilitar el inventario**" casilla de verificación

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8iKcRmm89l5NuKfKqa4K/inventory_autorisation.png" alt=""><figcaption><p>Habilitar el inventario</p></figcaption></figure>

### Autorización del agente

Una vez que se habilite el inventario, el campo para **"Autenticación del agente"** se vuelve relevante.

En el correspondiente **lista desplegable**, seleccionar **"OAuth – Credenciales del cliente"** para utilizar **Cliente OAuth** como fuente de autenticación.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/xvn8icl1YLTMXxQAKlwm/header_authoriztaion.png" alt=""><figcaption><p>Habilitar la autenticación OAuth para los agentes de GLPI</p></figcaption></figure>

### Crear el cliente OAuth

Crear un `Inventory`Cliente OAuth** que será utilizado por el agente. En **"Alcance"** sección, seleccionar ****** para autorizar el acceso a las funcionalidades de inventario.

!!! warning
    **Advertencia:** Recuerde que **copia la clave secreta inmediatamente**, ya que solo se mostrará una vez y no podrá recuperarse posteriormente.

Una vez que se crea el cliente, es importante guardar cuidadosamente la siguiente información:

* **ID del cliente**
* **Secreto del cliente**

Estos valores serán necesarios para configurar el agente en el siguiente paso.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/qevUHgvsEIMLH9cWTgnL/inventory_scope.png" alt=""><figcaption><p>Añadir inventario al alcance</p></figcaption></figure></div>

### Conectándose al agente

Para finalizar la configuración, agregue el `oauth-client-id``oauth-client-secret`** y ****** parámetros en la configuración del agente. Esta información permitirá que el agente se autentique correctamente con el servidor OAuth.

`oauth-client-id`* ****: copiar y pegar **ID del cliente** del cliente OAuth creado previamente.
`oauth-client-secret`* ****: copiar y pegar **Secreto del cliente** asociado con el mismo cliente OAuth.

Una vez que se ingresan estos parámetros, **guardar la configuración del agente**. El agente utilizará automáticamente estas credenciales para obtener un **token de acceso** y comunicarse de forma segura con el servidor.

<a href="https://glpi-agent.readthedocs.io/en/1.10/man/glpi-agent.html#server-authentication" class="button secondary">Configurar mis agentes de GLPI</a>


---