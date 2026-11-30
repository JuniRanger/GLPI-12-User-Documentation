> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/rules.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Reglas

## ¿Qué es una regla en GLPI?

Hay varios tipos de reglas en GLPI. Las reglas se utilizan para automatizar y simplificar ciertas tareas. Por ejemplo, puede asignar un elemento a una entidad durante una carga de inventario, conceder autorizaciones a un usuario cuando inicia sesión o asignar un ticket a través de un receptor de correo.

***

## ¿Cómo funcionan las reglas?

Las reglas en GLPI se componen de **criterios** y **acciones**. Le permiten automatizar el procesamiento en función de condiciones específicas.

**Ejemplo: asignar autorizaciones a un usuario**

Suponga que desea asignar automáticamente un perfil y una entidad a ciertos usuarios:

**Criterios:**

1. El tipo de autenticación es **externo** (diferente de la base de datos interna o LDAP).
2. El ID de usuario contiene `@mydomain.com`.

**Acciones:**

1. Asignar el **Perfil** de autoservicio.
2. Asignar la **entidad A**.
3. Habilitar **recursivo** en esta asignación.

***

## Las diferentes reglas

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h4><i class="fa-cloud-arrow-down">:cloud-arrow-down:</i></h4></td><td><strong>Reglas de inventario</strong></td><td><a href="https://help.glpi-project.org/glpi-12/administration/rules/inventory-rules.md">Reglas de inventario</a></td></tr><tr><td><h4><i class="fa-user-check">:user-check:</i></h4></td><td><strong>Reglas de asignación de autorizaciones</strong></td><td><a href="https://help.glpi-project.org/glpi-12/administration/rules/authorizations-assignment-rules.md">Reglas de asignación de autorizaciones</a></td></tr><tr><td><h4><i class="fa-grid-2-plus">:grid-2-plus:</i></h4></td><td><strong>Reglas para asignar una categoría al software</strong></td><td><a href="https://help.glpi-project.org/glpi-12/administration/rules/rules-for-assigning-a-category-to-software.md">Reglas para asignar una categoría al software</a></td></tr><tr><td><h4><i class="fa-circle-exclamation">:circle-exclamation:</i></h4></td><td><strong>Reglas de negocio para tickets</strong></td><td><a href="https://help.glpi-project.org/glpi-12/administration/rules/business-rules-for-tickets.md">Reglas de negocio para tickets</a></td></tr><tr><td><h4><i class="fa-clipboard-check">:clipboard-check:</i></h4></td><td><strong>Reglas de negocio para cambios y problemas</strong></td><td><a href="https://help.glpi-project.org/glpi-12/administration/rules/business-rules-for-changes-and-problems.md">Reglas de negocio para cambios y problemas</a></td></tr><tr><td><h4><i class="fa-empty-set">:empty-set:</i></h4></td><td><strong>Listas negras</strong></td><td><a href="https://help.glpi-project.org/glpi-12/administration/rules/blacklist.md">Lista negra</a></td></tr></tbody></table>

***

## ¿Qué operadores están disponibles en los criterios?

En las reglas de GLPI, necesita usar operadores para construir su regla. Por ejemplo, si el inicio de sesión **`contains`** @mydomain.com o si el grupo **`is`** infraestructura. Hay una serie de operadores disponibles para que pueda crear sus reglas de la manera más explícita y lógica posible.

Estos operadores le permiten construir reglas precisas adaptadas a sus necesidades y a la estructura de su organización.

Dependiendo del criterio seleccionado, los operadores ofrecidos por GLPI pueden variar.

<table><thead><tr><th>Operadores</th><th width="198">Descripción</th><th width="97">Valor de entrada</th><th width="263">Ejemplo (campo - operador - patrón)</th><th>Resultado</th></tr></thead><tbody><tr><td><strong>es</strong></td><td>Verdadero si el valor es estrictamente igual al criterio (no distingue entre mayúsculas y minúsculas).</td><td><code>Dell</code></td><td><code>Fabricante</code> <code>es</code> <code>Dell</code></td><td>✅</td></tr><tr><td><strong>no es</strong></td><td>Verdadero si el valor es diferente del criterio.</td><td><code>HP</code></td><td><code>Fabricante</code> <code>no es</code> <code>Dell</code></td><td>✅</td></tr><tr><td><strong>contiene</strong></td><td>Verdadero si el valor contiene el criterio como una subcadena.</td><td><code>HP LaserJet</code></td><td><code>Tipo</code> <code>contiene</code> <code>Laser</code></td><td>✅</td></tr><tr><td><strong>no contiene</strong></td><td>Verdadero si el valor no contiene el criterio.</td><td><code>HP LaserJet</code></td><td><code>Tipo</code> <code>no contiene</code> <code>Dell</code></td><td>✅</td></tr><tr><td><strong>empieza con</strong></td><td>Verdadero si el valor empieza con el criterio.</td><td><code>GLPI-123</code></td><td><code>Nombre</code> <code>empieza con</code> <code>GLPI</code></td><td>✅</td></tr><tr><td><strong>termina con</strong></td><td>Verdadero si el valor termina con el criterio.</td><td><code>PC-01</code></td><td><code>Nombre</code> <code>termina con</code> <code>01</code></td><td>✅</td></tr><tr><td><strong>la expresión regular coincide</strong></td><td>Verdadero si el valor coincide con la expresión regular dada.</td><td><code>GLPI-2025</code></td><td><code>Nombre</code> <code>la expresión regular coincide</code> <code>/GLPI-\d+/</code></td><td>✅</td></tr><tr><td><strong>la expresión regular no coincide</strong></td><td>Verdadero si el valor <strong>no</strong> coincide con la expresión regular dada.</td><td><code>GLPI-ABC</code></td><td><code>Nombre</code> <code>la expresión regular no coincide</code> <code>/\d+/gm</code></td><td>✅</td></tr><tr><td><strong>existe</strong></td><td>Comprueba si el campo está presente en los datos enviados al motor, independientemente de su contenido.</td><td><code>Descripción</code></td><td><code>nombre</code> <code>existe</code> <code>sí</code></td><td>✅</td></tr><tr><td><strong>no existe</strong></td><td>Comprueba si el campo no está presente en los datos enviados al motor.</td><td><code>Descripción</code></td><td><code>campo_ fantasma</code> <code>no existe</code> <code>sí</code></td><td>✅</td></tr><tr><td><strong>bajo</strong></td><td>Comprueba si un elemento (por ejemplo, Entidad, categoría) es un hijo o descendiente de un padre determinado en la jerarquía de GLPI.</td><td><code>París</code></td><td><code>Entidad</code> <code>bajo</code> <code>Francia</code></td><td>✅</td></tr><tr><td><strong>no bajo</strong></td><td>Comprueba si un elemento (por ejemplo, Entidad, categoría) no es un descendiente del padre especificado.</td><td><code>Lyon</code></td><td><code>Entidad</code> <code>no bajo</code> <code>París</code></td><td>✅</td></tr><tr><td><strong>está vacío</strong></td><td>Verdadero si el campo está vacío.</td><td></td><td><code>Nombre</code> <code>está vacío</code> <code>sí</code></td><td>✅</td></tr><tr><td><strong>es CIDR</strong></td><td>Verdadero si la dirección IP pertenece a la subred dada.</td><td><code>192.168.1.5</code></td><td><code>IP</code> <code>es CIDR</code> <code>192.168.1.0/24</code></td><td>✅</td></tr><tr><td><strong>no es CIDR</strong></td><td>Verdadero si la dirección IP no pertenece a la subred dada.</td><td><code>10.0.0.1</code></td><td><code>IP</code> <code>no es CIDR</code> <code>192.168.1.0/24</code></td><td>✅</td></tr><tr><td><strong>La fecha es anterior </strong></td><td>Verdadero si la fecha es estrictamente anterior al criterio.</td><td><code>2025-01-01</code></td><td><code>Fecha</code> <code>La fecha es anterior </code> <code>2025-06-01</code></td><td>✅</td></tr><tr><td><strong>La fecha es posterior </strong></td><td>Verdadero si la fecha es estrictamente posterior al criterio.</td><td><code>2025-12-01</code></td><td><code>Fecha</code> <code>La fecha es posterior </code> <code>2025-06-01</code></td><td>✅</td></tr><tr><td><strong>La fecha es igual </strong></td><td>Verdadero si la fecha es exactamente igual al criterio.</td><td><code>2025-09-26</code></td><td><code>Fecha</code> <code>La fecha es igual </code> <code>2025-09-26</code></td><td>✅</td></tr><tr><td><strong>La fecha no es igual </strong></td><td>Verdadero si la fecha es diferente del criterio.</td><td><code>2025-09-25</code></td><td><code>Fecha</code> <code>La fecha no es igual </code> <code>2025-09-26</code></td><td>✅</td></tr><tr><td><strong>ya está presente</strong></td><td>Verdadero si ya está presente</td><td></td><td></td><td></td></tr></tbody></table>


### Casos especiales

**Expresiones regulares en el motor de reglas de GLPI**

**Formato esperado:**

* El campo `pattern` debe contener una **expresión regular de PHP válida**, encerrada entre `/`.
  * Ejemplo correcto: `/GLPI-(\d+)/`
* La expresión se completa automáticamente con las `si` *banderas*:
  * s: Habilita el modo "dotall", que permite que el punto `.` también coincida con el carácter de salto de línea `\n`.
  * **i**: no distingue entre mayúsculas y minúsculas.
* Patrón de ejemplo: `/GLPI-(\d+)/` se convierte en `/GLPI-(\d+)/si` al ser evaluado.

**Cómo funciona:**

1. El motor ejecuta una `preg_match_all` en el valor del campo con el patrón.
2. Si se encuentra una o más coincidencias:
   * Cada grupo capturado se recupera y se agrega al arreglo `$regex_result`.
3. Si no se encuentra ninguna coincidencia, el criterio se evalúa como `false`.

**Múltiples grupos de captura:**

* Puede usar varios conjuntos de paréntesis en el patrón para capturar varios subvalores.
* Estos valores se pueden recuperar posteriormente en la acción **"Asignar el valor de la expresión regular"**.
* Los grupos capturados son accesibles con `#0`, `#1`, `#2`, etc., según su orden en el patrón.

**Ejemplo:**

* Patrón: `/GLPI-(\d+)-([A-Z]+)/`
* Campo: `GLPI-123-ABC`
* Resultado en `$regex_result`:
  * `#0` = `123`
  * `#1` = `ABC`

***

## ¿Qué acciones están disponibles?

En GLPI, las **acciones** definen qué debe suceder cuando se activa una regla. Le permiten, por ejemplo:

* **Modificar** un campo existente
* **Asignar un valor** a un menú desplegable
* **Agregar un valor** a un campo
* **Eliminar el valor** de un campo

Estas acciones se ejecutan automáticamente tan pronto como se cumplen las condiciones de la regla, lo que permite **automatizar el procesamiento** de los elementos y garantizar una **gestión coherente y eficiente**.

Dependiendo del campo seleccionado, las acciones ofrecidas por GLPI pueden variar.

<table data-search="false"><thead><tr><th>Acciones</th><th>Descripción</th><th>Ejemplo (campo - acción - valor)</th></tr></thead><tbody><tr><td><strong>Asignar</strong></td><td>Establece / reemplaza el valor de un campo</td><td><code>Ubicación</code> <code>Asignar</code> <code>París</code></td></tr><tr><td><strong>Agregar</strong></td><td>Agrega el valor a una lista existente</td><td><code>Solicitante</code> <code>Agregar</code> <code>John Doe</code></td></tr><tr><td><strong>Asignar el valor a partir de la expresión regular</strong></td><td>Asigna / reemplaza el valor extraído de una expresión regular</td><td><code>Entidad de la ETIQUETA</code> <code>Asignar el valor a partir de la expresión regular</code> <code>#0</code></td></tr><tr><td><strong>Agregar el resultado de la expresión regular</strong></td><td>Agrega el resultado de la expresión regular</td><td><code>Versión del sistema operativo</code> <code>Agregar el resultado de la expresión regular</code> <code>#1</code></td></tr><tr><td><strong>Asignar: equipo por dirección IP</strong></td><td>Asigna un equipo basándose en su dirección IP</td><td><code>Elemento asociado</code> <code>Asignar: equipo por dirección IP</code> <code>192.168.1.10</code></td></tr><tr><td><strong>Asignar: equipo por FQDN</strong></td><td>Asigna un equipo basándose en su FQDN</td><td><code>Elemento asociado</code> <code>Asignar: equipo por FQDN</code> <code>server1.example.com</code></td></tr><tr><td><strong>Asignar: equipo por MAC</strong></td><td>Asigna un equipo basándose en su dirección MAC</td><td><code>Elemento asociado</code> <code>Asignar: equipo por MAC</code> <code>00:37:6C:E2:EB:62</code></td></tr><tr><td><strong>Recalcular</strong></td><td>Recalcula automáticamente un valor</td><td><code>Prioridad</code> <code>Recalcular</code></td></tr><tr><td><strong>Eliminar</strong></td><td>Elimina el valor del campo</td><td><code>Tiempo para resolver</code> <code>Eliminar</code></td></tr><tr><td><strong>No calcular</strong></td><td>Evita el cálculo automático de un campo</td><td><code>Tiempo para asignar</code> <code>No calcular</code></td></tr><tr><td><strong>Enviar</strong></td><td>Envía una notificación</td><td><code>Recordatorios automáticos de SLAs</code> <code>Enviar</code> <code>Sí</code></td></tr><tr><td><strong>Enviar una solicitud de validación</strong></td><td>Envía una solicitud de validación</td><td><code>Enviar una solicitud de validación - Usuario</code> <code>Enviar</code> <code>John Doe</code></td></tr><tr><td><strong>Copiar del usuario</strong></td><td>Copia el valor del usuario</td><td><code>Ubicación</code> <code>Copiar del usuario</code></td></tr><tr><td><strong>Copiar predeterminado del usuario</strong></td><td>Copia el valor predeterminado del usuario</td><td><code>Grupo</code> <code>Copiar predeterminado del usuario</code></td></tr><tr><td><strong>Copiar el primer grupo del usuario</strong></td><td>Copia el primer grupo del usuario</td><td><code>Grupo</code> <code>Copiar el primer grupo del usuario</code></td></tr><tr><td><strong>Copiar del elemento</strong></td><td>Copia el valor de un elemento asociado</td><td><code>Grupo de técnicos</code> <code>Copiar del elemento</code></td></tr></tbody></table>

***

### Importación / Exportación

La exportación, importación y duplicación son posibles para todas las Reglas de negocio. Estas operaciones se pueden realizar de forma global desde la página principal de las Reglas de negocio, o de forma masiva desde los motores de búsqueda de las diversas Reglas de negocio a través de acciones masivas. Estas características son útiles, por ejemplo, al mover Reglas de negocio de un entorno de preproducción a un entorno de producción.

!!! info
    La exportación e importación utilizan un formato de archivo XML


---