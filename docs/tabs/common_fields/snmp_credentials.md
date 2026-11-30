[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tabs/common_fields/snmp_credentials.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Credenciales SNMP

Las credenciales SNMP son parámetros utilizados para permitir que GLPI interactúe con dispositivos de red a través del protocolo SNMP (Simple Network Management Protocol). Se utilizan para obtener automáticamente información sobre los dispositivos para la gestión de inventario.

## El papel de las credenciales SNMP en GLPI

### Identificación de dispositivos

GLPI utiliza las credenciales SNMP para consultar un dispositivo de red (como un switch, router o impresora) y obtener detalles específicos (nombre, versión del firmware, dirección IP, etc.).

### Recopilación de datos

Las credenciales permiten que GLPI recopile datos como:

* Estado del puerto.
* Direcciones MAC e IP.
* Detalles del hardware (modelo, fabricante, versión del software, etc.).

### Inventario automatizado

Con SNMP habilitado, GLPI puede enriquecer automáticamente el inventario de dispositivos sin necesidad de intervención manual.

## Credenciales SNMP principales en GLPI

### Nombre de la comunidad SNMP

Una "clave" compartida entre el cliente (GLPI) y el dispositivo, utilizada para la autenticación. Valor predeterminado:

* **público** (solo lectura)
* **privado** (leer/escribir).

### Versión de SNMP

GLPI admite múltiples versiones de SNMP:

* **SNMP v1**Versión básica, sin seguridad.
* **SNMP v2c**: Rendimiento mejorado, pero aún sin una seguridad sólida.
{% hint style="success" %}* SNMP v3**: Seguridad avanzada (autenticación y cifrado).

**
Para SNMP v3, se requieren credenciales de usuario con claves de autenticación y encriptación. Siempre que sea posible, recomendamos este método, ya que es más seguro.
{% endhint %}

### OID (Objetos de credenciales)

Utilizado para especificar la información que GLPI desea consultar (por ejemplo, `sysDescr`, `sysName`, `interfaces`, etc.).

### Dirección IP o FQDN del dispositivo

GLPI utiliza esta información para dirigirse a un dispositivo específico.

![Support agent for SNMP inventory](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Sw3KOjbGNKmCppgtcGGz/SNMP_credentials.png)Configurar las credenciales de SNMP en GLPI

### Habilitar el módulo SNMP

Asegurarse de que se haya activado el soporte para el agente de destino

## 

### Configurar las credenciales de SNMP

En **Administración** > **Inventario** > **Credenciales SNMP**, puede agregar o modificar parámetros específicos.


---