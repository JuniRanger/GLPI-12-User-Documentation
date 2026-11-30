> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/tabs/network-ports.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Puertos de red

Esta pestaña, llamada `Network ports` y visible en una entrada de `Computer`, permite administrar los puertos de red asociados a una computadora.

Un puerto de red representa la salida de una interfaz de red en un hardware determinado. Un puerto se caracteriza por un número y un nombre.

Es posible agregar una o más VLAN a un puerto de red; estas VLAN se definen mediante un nombre, un comentario opcional y un número de VLAN.

Se puede asociar uno o más [nombre de red](https://help.glpi-project.org/glpi-12/setup/dropdowns/internet.md) a cada puerto de red. Esto se puede hacer en la pestaña `Network name`.

!!! info
    Cuando un puerto de red tiene un solo nombre de red, este nombre se muestra en el formulario del propio puerto de red y es posible modificar el nombre directamente. También es posible modificar el nombre de red a través de su propio formulario, accesible haciendo clic en el enlace debajo del nombre.

    Cuando un puerto de red tiene varios nombres de red, la única forma de modificar los nombres de red es a través del formulario de nombre de red.

Los puertos de red pueden ser de diferentes tipos:

* puerto físico: ethernet, WiFi...
* `Virtual network port`: bucle local (loop-back), alias, agregados...
* punto a punto: red con conmutación (switched network)...

La pestaña `Network port` agrupa en una tabla los puertos disponibles en el equipo. El encabezado de la tabla contiene el número total de puertos y un enlace que permite elegir las opciones de visualización. Esto permite mostrar u ocultar selectivamente información como datos de red (IP...), características del puerto según su tipo, dirección MAC, VLAN...

!!! info
    GLPI permite presentar conexiones de red complejas con, por ejemplo, alias de puertos WiFi o Ethernet asociados a VLAN agrupadas en agregados...

## Gestión de puertos de red Ethernet

El protocolo Ethernet se utiliza clásicamente en redes internas.

Un puerto Ethernet se caracteriza por su tipo (par trenzado, fibra óptica monomodo/multimodo...), una velocidad de transferencia (10Mb, 100Mb, 1Gb, 10Gb...) y una dirección MAC. Es posible asociar al puerto una tarjeta de red y un conector de red.

Las conexiones Ethernet se realizan vinculando dos puertos Ethernet, lo que requiere que haya un puerto libre en cada equipo que se va a conectar. En general, una conexión vincula un puerto conectado a una computadora, un periférico o una impresora y un puerto conectado a un equipo de red (hub, switch).

## Gestión de puertos de red WiFi

El protocolo WiFi se utiliza ampliamente en redes inalámbricas.

Un puerto WiFi se caracteriza por el modo de la tarjeta de red (ad-hoc, punto de acceso, repetidor...), la versión del protocolo WiFi (a, b, g...) y su dirección MAX.

Es posible asociar una tarjeta de red al puerto, de manera similar a los puertos Ethernet.

Se puede asociar una red WiFi a un puerto determinado. Aparte de su nombre, una red WiFi tiene un ESSID y se caracteriza por su tipo:

*Infraestructura:* Red WiFi con uno o varios puntos de acceso y clientes conectados *Ad-hoc:* Red WiFi entre sistemas similares sin puntos de acceso

## Gestión de puertos de bucle local (local loop-back)

El bucle local es un puerto virtual utilizado por la mayoría de los equipos para la comunicación interna. Es este puerto el que se utiliza al conectarse a `localhost` o `127.0.0.1`.

El bucle local no tiene ningún atributo específico.

## Gestión de alias de puertos de red

Un alias de puerto de red es un puerto virtual que puede refinar un puerto físico.

En Linux, a cada VLAN, cuando se transmite ["con etiqueta" ("tagged")](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/tabs/glossary/tagged_vlan.md), se le asocia un alias de puerto, por ejemplo `eth2.50` para representar la VLAN 50 en el puerto `eth2`.

Un alias de puerto contiene su puerto base y una dirección MAC.

Tenga en cuenta que cuando se cambia el puerto de origen, la dirección MAC del nuevo puerto se asigna al alias de puerto.

## Gestión de agregados de puertos de red

Un agregado de puertos de red es un puerto virtual que permite agrupar varios puertos físicos.

En Linux, los agregados están representados por puentes (bridges) `bridges <http://www.linuxfoundation.org/collaborate/workgroups/networking/bridge>` que vinculan diferentes puertos. Del mismo modo, un firewall Ethernet utiliza un puente que vincula las interfaces que se van a filtrar.

Un agregado de puertos contiene los puertos de origen y una dirección MAC.

!!! info
    Cada eliminación o adición de un puerto de red se registra en el historial de la computadora.

!!! info
    Si se utiliza un inventario nativo o una herramienta de inventario de terceros, la información de los puertos de red se puede importar y actualizar automáticamente.


---