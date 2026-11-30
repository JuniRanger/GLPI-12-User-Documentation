> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/advanced-configuration/status.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Monitoreo de estado de GLPI

GLPI contiene un extremo útil para monitorear su salud en `/status.php` y el comando de CLI `system:status`. El extremo `/status.php` no requiere que haya iniciado sesión y, por lo tanto, solo muestra información básica de estado. La información sensible, como la versión de GLPI y los nombres y versiones de los plugins (que podrían usarse para identificar vulnerabilidades), no se muestra. La información del script de PHP y del comando de CLI se presenta como JSON. Sin embargo, la diferencia con el comando de CLI es que, dado que no es accesible desde la web, opcionalmente también puede recuperar información privada.

***

## Servicios

El estado de GLPI está separado en múltiples "servicios". Estos servicios se pueden listar usando el comando de CLI `system:list_services`.

Una lista no exhaustiva de los servicios disponibles:

* **db** : Base de datos (Principal y réplicas)
* **cas** : Servidor de Autenticación Central (CAS)
* **ldap** : LDAP/Active Directory
* **imap** : Servidor(es) de correo
* **mail\_collectors** : Recolectores de correo
* **crontasks** : Acciones automáticas
* **filesystem** : Acceso al sistema de archivos
* **plugins** : Estado de los plugins

***

## Endpoint de estado

Puede filtrar la salida a un servicio específico utilizando el parámetro de consulta `service`.

***

## Comando CLI

Similar al endpoint `/status.php`, el comando de la CLI `system:status` solo muestra la información de estado público de manera predeterminada. Sin embargo, dado que esta herramienta no está disponible desde la interfaz web, puede agregar la opción `-p` o `--private` para ver toda la información de estado.

Puede filtrar la salida a un servicio específico utilizando la opción `-s` o `--service`.


---