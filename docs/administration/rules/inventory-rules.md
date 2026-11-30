> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/rules/inventory-rules.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Reglas de inventario

Estas reglas determinan cómo se analizan e integran en la base de datos de GLPI los datos recopilados durante los inventarios automáticos de `GLPI Agent`. Los diferentes motores de reglas presentados a continuación se ejecutan en el **orden indicado**.

Para cada activo inventariado, los diferentes motores se detienen tan pronto se cumplen los criterios de una regla. Las demás reglas del motor no se probarán ni ejecutarán.

## Transformar tipos de elementos

Estas reglas le permiten reemplazar un tipo de activo detectado por el agente de GLPI con un tipo de activo personalizado.

Ejemplo: Esta regla permite que GLPI detecte automáticamente computadoras `Dell` del modelo `PowerEdge R740` y transformen el tipo de activo a **`Server`**.

Recuerde habilitar la capacidad **"Inventario"** en el activo personalizado para que aparezca en la lista de tipos de objetos que se pueden asignar.

### Criterios disponibles

| Nombre                                        | Descripción                                                  | Clave                      | Operador(es)                                                                                                                                                                                                              |
| ------------------------------------------- | ------------------------------------------------------------ | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Entidad de destino para el activo            | Entidad a la cual se adjuntará el activo durante el inventario. | `entities_id`            | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`                                                                                                      |
| Sistema de virtualización                       | Tipo de sistema de virtualización del activo.                   | `virtualmachinetypes_id` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`                                                                                                      |
| Estado                                      | Estado del activo                                                | `states_id`              | `is`, `is not`                                                                                                                                                                                                           |
| Inventario > Modelo                           | Modelo de sistema de virtualización de Activos.                           | `model`                  | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Fabricante                                | Fabricante del activo.                                          | `manufacturer`           | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Puerto de red > MAC              | Direcciones MAC de activos                                          | `mac`                    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Puerto de red > IP               | Direcciones IP de activos.                                          | `ip`                     | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `matches CIDR`, `does not match CIDR`, `is already present`, `is empty` |
| Inventario > Puerto de red > Descripción del puerto | Descripciones de puertos de red                                    | `ifdescr`                | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Puerto de red > Número de puerto      | Números de puerto de red                                         | `ifnumber`               | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Número de serie                   | Número de serie del Activo.                                         | `serial`                 | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > UUID                            | UUID de Activo.                                                  | `uuid`                   | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Agent > Device ID                           | Identificador del agente.                                            | `device_id`              | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Número de serie del SO                | Número de serie del sistema operativo.                              | `mskey`                  | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Nombre                            | Nombre del activo.                                                  | `name`                   | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Agente > Etiqueta de inventario                       | Etiqueta de inventario del agente.                                         | `tag`                    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Activo > Sistema operativo                    | Nombre del sistema operativo.                                | `osname`                 | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Activo > Sistema operativo > Comentarios         | Comentarios del sistema operativo.                            | `oscomment`              | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Activo > Tipo de elemento                           | Tipo de elemento inventariado (computadora, impresora, etc.).          | `itemtype`               | `is`, `is not`, `exists`, `does not exist`                                                                                                                                                                               |
| Activo > Dominio                              | Dominio al que pertenece el activo.                           | `domains_id`             | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Es parcial                                  | Indica si el inventario es parcial.                       | `partial`                | `is`, `is not`                                                                                                                                                                                                           |

### Acciones disponibles

| Nombre             | Descripción                                           | Clave     | Acciones |
| ------------------ | ------------------------------------------------------- | --------- | -------- |
| Asignar tipo de objeto | Asigne un tipo de objeto específico al activo inventariado. | `_assign` | `Assign` |

***

## Reglas para asignar objetos a entidades

Estas reglas le permiten definir automáticamente a qué **entidad de GLPI** debe vincularse un activo durante su inventario (creación o actualización), con el fin de respetar la jerarquía organizacional configurada en GLPI.

Ejemplo: Esta regla permite asignar automáticamente la entidad `Marketing` a los activos de tipo `Server` cuya dirección IP comience con `10.0.20.`

### Criterios disponibles

| Nombre                        | Descripción                                         | Clave       | Operadores                                                                                                                                                                             |
| --------------------------- | --------------------------------------------------- | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Etiqueta de inventario        | Etiqueta de inventario del activo.                  | `tag`       | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Dominio                      | Dominio al que pertenece el activo.                  | `domain`    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Subred                      | Subred del activo.                                | `subnet`    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `matches CIDR`, `does not match CIDR` |
| Dirección IP                  | Lista de IPs de activos.                                  | `ip`        | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `matches CIDR`, `does not match CIDR` |
| Nombre del equipo              | Nombre del activo.                                  | `name`      | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Número de serie               | Número de serie del activo.                         | `serial`    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Tipo de ítem                   | Tipo de activo inventariado (computadora, impresora, etc.). | `itemtype`  | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Sistema operativo > Comentarios | Comentarios del sistema operativo.                   | `oscomment` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Origen                      | Origen de la importación.                               | `_source`   | `is`, `is not`                                                                                                                                                                         |

### Acciones disponibles

| Nombre                   | Descripción                                                  | Clave                   | Acciones                  |
| ---------------------- | ------------------------------------------------------------ | ----------------------- | ------------------------- |
| Entidad                | Asigna el elemento a una entidad específica.                | `entities_id`           | `Assign`                  |
| Ubicación               | Asigna el elemento a una ubicación específica.                     | `locations_id`          | `Assign`                  |
| Entidad desde etiqueta   | Asigna la entidad basándose en una expresión regular en la etiqueta. | `_affect_entity_by_tag` | `Assign value from regex` |
| Rechazar importación     | Ignora la importación del elemento.                              | `_ignore_import`        | `Yes`                     |
| Subentidades           | Aplica la asignación de entidad de forma recursiva a las subentidades.   | `is_recursive`          | `Yes / no`                |
| Grupo responsable      | Asigna el grupo responsable.                                | `groups_id_tech`        | `Assign`                  |
| Técnico responsable | Asigna el técnico responsable.                           | `users_id_tech`         | `Assign`                  |

***

## Reglas de ubicación

Estas reglas se utilizan para asignar automáticamente una ubicación de GLPI a un activo.

Ejemplo: Esta regla permite asignar automáticamente la ubicación `Paris` a los Activos de tipo `Server` cuya dirección IP comienza con `10.0.20.`

### Criterios disponibles

| Nombre                        | Descripción                                            | Clave       | Operadores                                                                                                                                                                               |
| --------------------------- | ------------------------------------------------------ | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Inventario > Tipo de elemento | Tipo de elemento inventariado (computadora, impresora, etc.). | `itemtype`  | `is`, `is not`, `exists`, `does not exist`                                                                                                                                             |
| Agente > Etiqueta de inventario       | Etiqueta de inventario del Activo.                                 | `tag`       | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Dominio                      | Dominio de red al que pertenece el activo.             | `domain`    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Subred                      | Lista de las subredes del activo.                           | `subnet`    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `matches CIDR`, `does not match CIDR` |
| Puerto de red > IP           | Lista de las IP del activo.                               | `ip`        | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `matches CIDR`, `does not match CIDR` |
| Nombre                        | Nombre del activo.                                          | `name`      | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Número de serie               | Número de serie del Activo.                                 | `serial`    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |
| Sistema operativo > Comentarios | Comentarios asociados al sistema operativo del activo. | `oscomment` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                        |

### Acciones disponibles

| Nombre     | Descripción                    | Clave            | Acciones                                          |
| -------- | ------------------------------ | -------------- | ------------------------------------------------ |
| Ubicación | Asignar una ubicación al activo | `locations_id` | `Assign`, `Assign value from regular expression` |

***

## Reglas de importación y vinculación de equipos (Activos)

Estas reglas definen cómo GLPI busca activos para determinar si debe actualizar un elemento existente o crear uno nuevo. Esto ayuda a prevenir duplicados y garantiza la consistencia y confiabilidad de la base de datos.

Hay dos tipos de reglas:

1. **Reglas por tipo de activo**\
   Estas reglas se aplican específicamente a un tipo de activo (computadora, servidor, impresora, etc.). Permiten definir un comportamiento específico según la categoría de hardware.
2. **Reglas globales**\
   Estas reglas se aplican a todos los tipos de activos sin distinción. Por ejemplo, conciliar y actualizar un activo a partir de la dirección MAC del mismo.

!!! warning
    En general, las reglas de conciliación nativas de GLPI son suficientes para garantizar la conciliación correcta de los activos en la gran mayoría de los casos.

    Cualquier adición o adaptación de estas reglas debe realizarse con precaución y probarse previamente en un entorno de pruebas para garantizar su correcto funcionamiento antes de cualquier implementación en producción.

### Criterios disponibles

| Nombre                                                 | Descripción                                                | Clave                    | Operadores                                                                                                                                                                                                               |
| ---------------------------------------------------- | ---------------------------------------------------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Entidad de destino para el activo                         | Entidad GLPI del activo                                   | `entities_id`            | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`                                                                                                      |
| Sistema de virtualización                                | Tipo de virtualización                                     | `virtualmachinetypes_id` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`                                                                                                      |
| Estado                                               | Estado del activo                                               | `states_id`              | `is`, `is not`                                                                                                                                                                                                           |
| Inventario > Modelo                                    | Modelo de activo                                                | `model`                  | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Fabricante                                         | Fabricante de activo                                         | `manufacturer`           | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Puerto de red > MAC                       | Lista de direcciones MAC de activos                                | `mac`                    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Puerto de red > IP                      | Lista de direcciones IP de activos                                 | `ip`                     | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `matches CIDR`, `does not match CIDR`, `is already present`, `is empty` |
| Inventario > Puerto de red > Descripción del puerto          | Descripción de los puertos de red del activo                         | `ifdescr`                | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Puerto de red > Número de puerto               | Números de puerto de red del activo                                 | `ifnumber`               | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Número de serie                            | Número de serie del activo                                        | `serial`                 | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > UUID                                     | UUID del Activo                                                 | `uuid`                   | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Agente > ID de dispositivo                                    | Identificador del agente.                                          | `device_id`              | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Número de serie del sistema operativo           | Número de serie del sistema operativo                             | `mskey`                  | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Nombre                                     | Nombre del activo                                                 | `name`                   | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Agente > Etiqueta de inventario                                | Etiqueta de inventario de Activos                                        | `tag`                    | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Sistema operativo                         | Nombre del sistema operativo                                      | `osname`                 | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Sistema operativo > Comentarios              | Comentarios asociados con el sistema operativo              | `oscomment`              | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Inventario > Tipo de ítem                                | Tipo de ítem inventariado                                      | `itemtype`               | `is`, `is not`, `exists`, `does not exist`                                                                                                                                                                               |
| Inventario > Dominio                                   | Dominios asociados con el activo                          | `domains_id`             | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `is already present`, `is empty`                                        |
| Elemento vinculado                                          |                                                            | `linked_item`            | `is already present`                                                                                                                                                                                                     |
| General > Restringir la búsqueda a una entidad definida        | Limita la búsqueda a una entidad específica                     | `entityrestrict`         | `Yes`                                                                                                                                                                                                                    |
| General > Restringir los criterios al mismo puerto de red | Aplica la regla solo a los criterios del mismo puerto de red | `link_criteria_port`     | `Yes`                                                                                                                                                                                                                    |
| General > Solo estos criterios en los datos                | Aplica únicamente los criterios definidos en esta regla             | `only_these_criteria`    | `Yes`                                                                                                                                                                                                                    |
| Es parcial                                           | Indica si la importación es parcial                         | `partial`                | `is`, `is not`                                                                                                                                                                                                           |

### Operadores específicos

| Operadores                                      | Descripción                                                                                                                                                  | Valor de entrada                                 | Ejemplo (campo - operador - patrón)                                                                                              | Resultado                                                                                                                                                                                                |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Restringir la búsqueda dentro de una entidad definida**    | Limita la búsqueda de un equipo existente a la entidad de destino del inventario. Clave: `entityrestrict`                                                | Ninguno, el criterio se activa con `yes` | `Restrict search within a defined entity` - `yes`                                                                                 | La regla debe vincular el inventario únicamente a equipos ubicados dentro de la entidad definida.                                                                                                                 |
| **Restringir los criterios al mismo puerto de red** | Requiere que los criterios de red (dirección MAC, dirección IP, nombre o número de puerto) se encuentren en el mismo puerto de red del equipo. Clave: `link_criteria_port` | Ninguno, el criterio se activa con `yes` | `MAC Address` - `is already present` ; `IP Address` - `is already present` ; `Restrict criteria to the same network port` - `yes` | Sin este criterio, la MAC y la IP pueden pertenecer a dos puertos diferentes del mismo equipo. Con este criterio, el equipo solo se retiene si un solo puerto transporta tanto la MAC como la IP. |
| **Solo estos criterios en los datos**                | Aplica la regla solo si los datos de inventario no contienen otros criterios que los utilizados en la regla. Clave: `only_these_criteria`                               | Ninguno, el criterio se activa con `yes` | `Serial Number` - `exists` ; `Only these criteria in data` - `yes`                                                                | La regla se aplica si el inventario solo devuelve el número de serie. Si el inventario también contiene una dirección MAC o un UUID, la regla no se aplica y GLPI pasa a la siguiente regla.                    |

### Acciones disponibles

| Nombre              | Descripción                                                                                     | Clave              | Acciones           |
| ----------------- | ----------------------------------------------------------------------------------------------- | ---------------- | ------------------ |
| Vincular al inventario | Permite vincular el activo al inventario                                                       | `_inventory`     | `Link if possible` |
| Rechazar importación     | Permite rechazar la importación del activo y registra el evento en el historial de equipos rechazados. | `_ignore_import` | `Ignore import`    |

### Posibles valores para la acción `Link if possible`

| Nombre                                         | Descripción                                                                                                       |
| -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `Link if possible`                           | Actualizar el activo si es posible; de lo contrario, crearlo.                                                               |
| `Link if possible, otherwise import refused` | Actualizar el activo si es posible; de lo contrario, rechazar la importación y registrar el evento en el historial de equipos rechazados. |
| `Import refused (no logs)`                   | Se rechaza la importación sin registrar el evento en el historial de equipos rechazados.                              |

### Historial de equipos rechazados

Cuando GLPI rechaza la importación del activo debido a reglas activas (importación rechazada con registro), el evento de rechazo se registrará en el historial de equipos rechazados. Encontrará la regla que provocó el rechazo de la importación.

Ejemplo: este activo fue rechazado porque el campo `name` no está poblado en los datos de inventario. Se puede ver que la regla **Computer constraint (name)** es la causa de este rechazo.

Puede recuperar el archivo de inventario (1) o reiniciar la importación (2) una vez que sus reglas se hayan adaptado, para verificar su correcto funcionamiento.

### Configuración predeterminada

Si desea restablecer las reglas de conciliación de hardware para volver a las reglas nativas de GLPI, hay un botón de restablecimiento disponible para este propósito.

!!! danger
    Esta acción **reemplaza todas las reglas**, incluidas las reglas nativas, así como las que haya creado o personalizado.

***

## Diccionarios

Los diccionarios en GLPI permiten **optimizar y estandarizar los datos importados**. Se utilizan, en particular, para **normalizar los nombres de fabricantes, modelos, software, tipos o sistemas operativos**, con el fin de evitar duplicados, variaciones ortográficas e inconsistencias en la base de datos.

### Software

#### Criterios

| Nombre                      | Descripción                | Clave              | Operadores                                                                                                                                                                                   | Ejemplo          |
| ------------------------- | -------------------------- | ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- |
| Software                  | Nombre del software      | `name`             | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regular expression matches`, `regular expression does not match`, `exists`, `does not exist`                   | `Microsoft Word` |
| Editor                    | Editor de software            | `manufacturer`     | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                             | `Microsoft`      |
| Entidad                    | Entidad de software            | `entities_id`      | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`, `under`, `not under`, `under`, `not under` | `Root Entity`    |
| Categorías de herramientas de inventario | Categorías de agentes de inventario | `_system_category` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist`                                             | `Office`         |

#### Acciones

| Nombre                 | Descripción                           | Clave                   | Acciones                                            |
| -------------------- | ------------------------------------- | ----------------------- | --------------------------------------------------- |
| Software             | Asignar software                       | `name`                  | `Assign regex result`                               |
| Ignorar importación  | Ignorar software al importar           | `_ignore_import`        | `Yes`                                               |
| Versión              | Asigne una versión al software      | `version`               | `Assign`, `Assign regex result`, `Add regex result` |
| Editor               | Asigne un fabricante al software | `manufacturer`          | `Assign`, `Assign regex result`, `Add regex result` |
| Vinculable a un ticket | Es vinculable a un ticket               | `is_helpdesk_visible`   | `Yes / No`                                          |
| Entidad               | Asignar una entidad al software      | `new_entities_id`       | `Assign`                                            |
| Categoría             | Asignar una categoría al software     | `softwarecategories_id` | `Assign`, `Assign regex result`                     |

### Fabricantes

#### Criterios

| Nombre         | Descripción       | Clave    | Operadores                                                                                                                                       | Ejemplo     |
| ------------ | ----------------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| Fabricante | Nombre del fabricante | `name` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Microsoft` |

#### Actions

| Nombre         | Descripción           | Clave    | Acciones                                   |
| ------------ | --------------------- | ------ | ----------------------------------------- |
| Fabricante | Asignar un fabricante | `name` | `Assign regex result`, `Add regex result` |

### Impresoras

#### Criterios

| Nombre         | Descripción          | Clave            | Operadores                                                                                                                                       | Ejemplo            |
| ------------ | -------------------- | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ |
| Nombre         | Nombre de impresora         | `name`         | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `HP LaserJet 1020` |
| Fabricante | Fabricante de impresoras | `manufacturer` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `HP`               |
| Comentarios     | Comentario de impresora      | `comment`      | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Network printer`  |

#### Acciones

| Nombre            | Descripción                | Clave              | Acciones                         |
| --------------- | -------------------------- | ---------------- | ------------------------------- |
| Nombre            | Nombre de impresora               | `name`           | `Assign`, `Assign regex result` |
| Ignorar importación   | Ignorar impresora al importar   | `_ignore_import` | `Yes`                           |
| Fabricante    | Fabricante de impresoras       | `manufacturer`   | `Assign`                        |
| Tipo de gestión | Establecer la gestión en "global" | `is_global`      | `Assign`                        |

### Modelos de computadoras

#### Criterios

| Nombre         | Descripción          | Clave            | Operadores                                                                                                                                       | Ejemplo       |
| ------------ | -------------------- | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------- |
| Modelo        | Nombre del modelo de monitor   | `name`         | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Dell U2720Q` |
| Fabricante | Fabricante de monitor | `manufacturer` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Dell`        |

#### Acciones

| Nombre  | Descripción    | Clave    | Acciones                                             |
| ----- | -------------- | ------ | --------------------------------------------------- |
| Modelo | Asignar un modelo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Modelos de monitor

#### Criterios

| Nombre         | Descripción          | Clave            | Operadores                                                                                                                                       | Ejemplo       |
| ------------ | -------------------- | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------- |
| Modelo        | Nombre del modelo del monitor   | `name`         | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Dell U2720Q` |
| Fabricante | Fabricante de monitores | `manufacturer` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Dell`        |

#### Acciones

| Nombre  | Descripción    | Clave    | Acciones                                             |
| ----- | -------------- | ------ | --------------------------------------------------- |
| Modelo | Asignar un modelo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Modelos de impresora

#### Criterios

| Nombre         | Descripción          | Clave          | Operadores                                                                                                                                       | Ejemplo                |
| ------------ | -------------------- | ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| Modelo       | Nombre del modelo de impresora | `name`       | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `HP LaserJet Pro M404` |
| Fabricante | Fabricante de impresoras | fabricante | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `HP`                   |

#### Actions

| Nombre  | Descripción    | Clave    | Acciones                                             |
| ----- | -------------- | ------ | --------------------------------------------------- |
| Modelo | Asignar un modelo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Modelos de periféricos

#### Criterios

| Nombre         | Descripción             | Clave          | Operadores                                                                                                                                       | Ejemplo                |
| ------------ | ----------------------- | ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| Modelo        | Nombre del modelo del periférico   | nombre         | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Logitech MX Master 3` |
| Fabricante | Fabricante de periféricos | fabricante | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Logitech`             |

#### Actions

| Nombre  | Descripción    | Clave    | Acciones                                             |
| ----- | -------------- | ------ | --------------------------------------------------- |
| Modelo | Asignar un modelo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Modelos de hardware de red

#### Criterios

| Nombre         | Descripción                   | Clave          | Operadores                                                                                                                                      | Ejemplo      |
| ------------ | ----------------------------- | ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Modelo        | Nombre del modelo de hardware de red   | nombre         | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Cisco 2960` |
| Fabricante | Fabricante de hardware de red | fabricante | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Cisco`      |

#### Actions

| Nombre  | Descripción    | Clave    | Acciones                                             |
| ----- | -------------- | ------ | --------------------------------------------------- |
| Modelo | Asignar un modelo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Modelos de teléfonos

#### Criterios

| Nombre         | Descripción            | Clave          | Operadores                                                                                                                                       | Ejemplo     |
| ------------ | ---------------------- | ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| Modelo        | Nombre del modelo de teléfono   | nombre         | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `iPhone 15` |
| Fabricante | Fabricante de teléfonos | fabricante | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Apple`     |

#### Actions

| Nombre  | Descripción    | Clave    | Acciones                                             |
| ----- | -------------- | ------ | --------------------------------------------------- |
| Modelo | Asignar un modelo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Modelo de Activo personalizable

#### Criterios

| Nombre         | Descripción        | Clave          | Operadores                                                                                                                                      | Ejemplo     |
| ------------ | ------------------ | ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| Modelo       | Nombre del modelo de teléfono | nombre         | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `iPhone 15` |
| Fabricante | Fabricante de teléfonos | fabricante | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Apple`     |

#### Actions

| Nombre  | Descripción    | Clave    | Acciones                                             |
| ----- | -------------- | ------ | --------------------------------------------------- |
| Modelo | Asignar un modelo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Tipos de monitor

#### Criterios

| Nombre | Descripción  | Clave    | Operadores                                                                                                                                       | Ejemplo      |
| ---- | ------------ | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Tipo | Tipo de monitor | `name` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `LCD Screen` |

#### Acciones

| Nombre | Descripción | Clave | Acciones |
| ---- | ------------- | ------ | --------------------------------------------------- |
| Tipo | Asignar un tipo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Tipos de impresora

#### Criterios

| Nombre | Descripción  | Clave    | Operadores                                                                                                                                       | Ejemplo |
| ---- | ------------ | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| Tipo | Tipo de impresora | `name` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Laser` |

#### Actions

| Nombre | Descripción | Clave | Acciones |
| ---- | ------------- | ------ | --------------------------------------------------- |
| Tipo | Asignar un tipo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Tipos de computadoras

#### Criterios

| Nombre | Descripción   | Clave    | Operadores                                                                                                                                       | Ejemplo  |
| ---- | ------------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| Tipo | Tipo de computadora | `name` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Laptop` |

#### Acciones

| Nombre | Descripción   | Clave    | Acciones                                             |
| ---- | ------------- | ------ | --------------------------------------------------- |
| Tipo | Asignar un tipo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Tipos de teléfono

#### Criterios

| Nombre | Descripción | Clave    | Operadores                                                                                                                                       | Ejemplo      |
| ---- | ----------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Tipo | Tipo de teléfono  | `name` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Smartphone` |

#### Actions

| Nombre | Descripción   | Clave    | Acciones                                             |
| ---- | ------------- | ------ | --------------------------------------------------- |
| Tipo | Asignar un tipo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Tipos de hardware de red

#### Criterios

| Nombre | Descripción           | Clave    | Operadores                                                                                                                                      | Ejemplo  |
| ---- | --------------------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| Tipo | Tipo de hardware de red | `name` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Switch` |

#### Acciones

| Nombre | Descripción   | Clave    | Acciones                                             |
| ---- | ------------- | ------ | --------------------------------------------------- |
| Tipo | Asignar un tipo | `name` | `Assign`, `Assign regex result`, `Add regex result` |

### Tipos de periféricos

#### Criterios

| Nombre | Descripción     | Clave    | Operadores                                                                                                                                       | Ejemplo    |
| ---- | --------------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| Tipo | Tipo de periférico | `name` | `is`, `is not`, `contains`, `does not contain`, `starts with`, `ends with`, `regex matches`, `regex does not match`, `exists`, `does not exist` | `Keyboard` |

#### Actions

| Nombre | Descripción   | Clave    | Acciones                                                                                             |
| ---- | ------------- | ------ | --------------------------------------------------------------------------------------------------- |
| Tipo | Asignar un tipo | `name` | `Assign`, `Assign the result of the regular expression`, `Add the result of the regular expression` |

Para los diccionarios relacionados con **sistemas operativos**, GLPI proporciona reglas nativas **por defecto**, pero están **deshabilitadas**.

Estas reglas permiten, entre otras cosas,:

* **Estandarizar los nombres de los sistemas operativos importados** (p. ej., "Windows 10 Pro" o "Win 10" → "Windows 10 Professional").
* **Reconocer y clasificar versiones y ediciones de sistemas operativos**.

Como parte de la oferta de **GLPI-Network**, es posible **obtener un archivo de importación de reglas** para los diccionarios de software.

Este archivo permite:

* **Importar de forma rápida y estandarizada** una lista de reglas preconfiguradas en el motor de diccionarios de software de GLPI.
* **Aplicar automáticamente reglas de normalización**, con el fin de evitar duplicados o variaciones en los nombres de software.


---