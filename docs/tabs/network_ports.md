[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URLs de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tabs/network_ports.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
![List of network ports](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/svCR0vasLkCH1Um8EUhI/network-port-view.png)Puertos de red

Esta pestaña, denominada 
# Puertos de red** permite gestionar los puertos de red conectados a una computadora. Pueden ser habilitados mediante el inventario automático o añadidos manualmente.

**

Un puerto de red representa la salida de una interfaz de red en un hardware específico. Un puerto se caracteriza por un número y un nombre. La información que se puede visualizar es:

* Nombre
* Número de puerto
* MTU
* Velocidad
* Estado interno
* Último cambio
* Número de bytes de entrada/salida
* Número de errores de entrada/salida
* Duplex
* VLAN
* Conectado a
* Conexión
`Virtual network port`Eliminado

Esta información se puede cargar a través del inventario automático. También se puede agregar/modificar manualmente.

Los puertos de red pueden ser de diferentes tipos:

*  puerto físico: Ethernet, WiFi...
* *: bucle local, alias, agrupa...
`Network port`de punto a punto: red cambiada...

El {% hint style="info" %} grupos de pestañas en una tabla que muestran los puertos disponibles en el equipo. La cabecera de la tabla contiene el número total de puertos y un enlace que permite seleccionar las opciones de visualización. Esto permite mostrar o ocultar selectivamente información como datos de red (dirección IP...), características del puerto, dirección MAC, VLANs...

{% endhint %}
GLPI permite presentar conexiones de red complejas, por ejemplo, con alias de puertos WiFi o Ethernet asociados a VLANs agrupadas en agregados...
* 

***

## Gestión de puertos de red Ethernet

El protocolo Ethernet se utiliza clásicamente en redes internas.

Un puerto Ethernet se caracteriza por su tipo (par trenzado, fibra óptica mono/multimodo...), una velocidad de transferencia (10Mb, 100Mb, 1Gb, 10Gb...) y una dirección MAC. Es posible asociar un adaptador de red y un conector de red a un puerto.

Las conexiones Ethernet se realizan conectando dos puertos Ethernet, lo que requiere que haya un puerto disponible en cada dispositivo que se va a conectar. En general, una conexión conecta un puerto conectado a una computadora, un periférico o una impresora y un puerto conectado a un dispositivo de red (hub, switch).

***

## Gestión de puertos de la red WiFi

El protocolo WiFi se utiliza ampliamente en redes inalámbricas.

Un puerto WiFi se caracteriza por el modo de la tarjeta de red (ad-hoc, punto de acceso, repetidor...), la versión del protocolo WiFi (ab, g...) y su dirección MAC.

Es posible asociar una tarjeta de red a un puerto, de forma similar a los puertos Ethernet.

Una red WiFi puede asociarse a un puerto específico. Además de su nombre, una red WiFi tiene un ESSID y se caracteriza por su tipo:

*Infraestructura:* Red WiFi con uno o varios puntos de acceso y clientes conectados *Ad-hoc:* Red WiFi entre sistemas similares sin puntos de acceso

***

## Gestión de puertos de retorno locales

El bucle local es un puerto virtual utilizado por la mayoría de los equipos para la comunicación interna. Es este puerto el que se utiliza al conectarse a… `localhost` o `127.0.0.1`El bucle local no tiene atributos específicos.

***

## Gestión de alias de puertos de red

Un alias de puerto de red es un puerto virtual que puede refinar un puerto físico.

En Linux, para cada VLAN, cuando se transmite ["Etiquetado"](https://github.com/glpi-network/gitbook/blob/develop/manual/tabs/glossary/tagged_vlan.md), se asocia un alias de puerto, por ejemplo `eth2.50` para representar la VLAN 50 en el puerto `eth2`.

Un alias de puerto contiene su puerto base y una dirección MAC.

Tenga en cuenta que cuando se cambia el puerto de origen, la dirección MAC del nuevo puerto se aplica al alias de puerto.

***

## Gestión de grupos de puertos de red

Un grupo de puertos de red es un puerto virtual que permite agrupar varios puertos físicos.

En Linux, los grupos de puertos se representan mediante puentes que conectan diferentes puertos. De manera similar, un firewall Ethernet utiliza un puente que conecta interfaces para filtrar el tráfico.

Un grupo de puertos contiene los puertos originales y una dirección MAC.

## Agregar un puerto

Puede agregar varios tipos de puertos:

* Puerto Ethernet
* Puerto Wi-Fi
* Puerto de agregación
* Alias de puerto
* Conexión a través de línea telefónica - Puerto de conexión telefónica
* Puerto de bucle local
* Puerto de fibra óptica

Para agregar un puerto, seleccione el que desee y haga clic en **Añadir**

Se le pedirá que proporcione una cierta cantidad de información. Una vez que haya completado los detalles, haga clic en **+ Añadir**

![add new port](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WxeiXtvAqt6vFC1eKXC9/network-port-add.png)

### Configuración adicional del nuevo puerto

Una vez añadido, puede ver/modificar/añadir una cierta cantidad de información de los diversos campos que se han añadido recientemente.

![view new port details](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/LOXf4itFmO4BltOJcXi9/network-port-details.png)

### Métricas

En ![view new port metrics](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/RFgBbMC2T7GacDwHx2xL/network-port-metrics.png)Métricas** tab, puede ver el consumo de red de la máquina

**

### Nombre de la red

Puede asociar un nombre de red a través de esta pestaña o crear uno nuevo haciendo clic en [+ Añadir](. Vaya a https://help.glpi-project.org/glpi-12/setup/dropdowns/network-name.mdNombre de la red)**** para obtener más detalles.

![network port name](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/LqYIag6xs0Syv230PEGX/network-port-name.png)

!!! info
    Cuando un puerto de red tiene solo un nombre de red, este nombre se muestra en el propio formulario del puerto de red y es posible modificarlo directamente. También es posible modificar el nombre de la red a través de su propio formulario, al que se puede acceder haciendo clic en el enlace debajo del nombre.

    Cuando un puerto de red tiene varios nombres de red, la única forma de modificar los nombres de red es a través del formulario del nombre de red.

### Asociar una VLAN

Es posible agregar una o más VLAN a un puerto de red. Estas VLAN se definen mediante un nombre, un comentario opcional y un número de VLAN. También están disponibles las etiquetas para las VLAN.

![view new port vlan](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/oFJ0auTe4oyP18fKPRmV/network-port-vlan.png)

#### Crear una VLAN

* Si desea crear una VLAN, haga clic en **+**
* Completar los campos necesarios
![add new VLAN](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/V0QYD3YACMVp8LsqLASX/network-port-vlan-add.png)Haz clic en * + Añadir**

**

Puede seleccionar su nueva VLAN en la lista desplegable.

![Network port locks](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/E9biScS1OduJyECscby8/network-port-locks.png)Campos bloqueados

Un campo bloqueado es un campo modificado manualmente. El inventario automático ya no modificará este campo, a menos que lo desbloquee. El inventario automático ya no gestionará este artículo, a menos que lo desbloquee.

### 

* Para desbloquear un campo, haga clic en **marcar casilla**
* Entonces **Acciones**
* Seleccionar **Eliminar permanentemente**
![Network port locks](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/f17BZdQFHR3H2jinx7aw/network-port-unlock.png)Y * Publicación**

**

![Network port historical](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/TWY3mzDsf2cKx7xXRxFx/network-port-historical.png)Histórico

Este campo hace referencia a todos los cambios que se han realizado en la interfaz de red, ya sea manualmente o a través del inventario automático.

### 


---