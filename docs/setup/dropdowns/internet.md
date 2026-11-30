# Dropdowns de Internet

El protocolo IP se representa en varias formas:

*   Direcciones IP
*   Redes IP
*   ZXQ00005

Un dispositivo se conecta a una red a través de [puertos de red](ZXQ00003).

A un puerto de red, se asocia uno o más nombres de red (ver abajo).

Un nombre de red puede pertenecer a una dominio de Internet. Puede contener una o varias direcciones IP (ver abajo) y puede tener varios alias.

Una dirección IP pertenece a una red de IP (ver abajo).

A nivel del protocolo IP, las redes son either IPv4 o IPv6.

ZXQ00006

GLPI maneja IPv4 e IPv6 de manera diferente. Las únicas diferencias son el formato de las direcciones y máscaras.

ZXQ00007

ZXQ00008 es una dirección IP de IPv4, mientras que ZXQ00009 es una dirección IP de IPv6.

GLPI considera a IPv4 como un subconjunto de IPv6 a través de direcciones IP IPv4-mapeadas e las trata de la misma manera.

GLPI utiliza dos representaciones para las direcciones IP (IPv6 y IPv4):

*   La representación binaria permite a GLPI realizar el análisis de las relaciones entre redes, direcciones e máscaras. Es inaccesible para el usuario.
*   La representación textual se utiliza para mostrar y ingresar datos.

Las direcciones IP de IPv4 y máscaras se representan en su forma clásica (por ejemplo, ZXQ00010 o ZXQ00011). En esta forma, puedes omitir 1 a 3 ceros al frente en cada grupo. Las máscaras de IPv6 se representan en la forma del prefijo de subred (es decir, el número de bits que tienen 1 en la máscara).

## Redes IP

Las redes IP permiten definir la topología de red. Permiten agrupar una serie de direcciones IP según el plan de dirección de la red definido por los administradores de la red.

**Glosario**

*   **Dirección IP**: Una dirección única asignada a un dispositivo en una red.
*   **Red de IP**: Un conjunto de direcciones IP que se utilizan para comunicarse entre dispositivos en una red.
*   **Puerto de red**: Un punto de conexión entre dos redes o dispositivos en una red.
*   **Nombre de red**: Un nombre único asignado a un puerto de red.
*   **Dominio de Internet**: Una parte de la Internet que se identifica con un dominio específico (por ejemplo, `example.com`).
*   **Alias**: Un nombre alternativo para una dirección IP o red.
*   **Máscara de IPv4**: Un número binario que se utiliza para definir la cantidad de bits que se utilizan en una dirección IP para identificar la subred.
*   **Máscara de IPv6**: Un prefijo de subred que se utiliza para definir la cantidad de bits que se utilizan en una dirección IP para identificar la subred.

Pueden ser nesting, y la jerarquía de redes IP depende de las direcciones e indicadores de estas redes así como de sus identidades asociadas. Por ejemplo, `192.168.1.0/255.255.255.0` es una subred de `192.168.0.0/255.255.254.0`.

!!! warning
    La jerarquía se maneja implicitamente y no puede ser modificada manualmente.

Una red está compuesta por al menos una dirección y un indicador. Un puente puede estar incluido de manera opcional.

Una red se dice que es addressable si se utiliza para la ruta interna de ordenadores. En otras palabras, su máscara de subred y su puente se utilizan por todos los equipos en la red (si uno o más ordenadores no tienen la misma información, esto puede causar problemas de ruteo...). Generalmente una red con un puente es addressable porque el puente es conocido por todos los equipos y solo puede pertenecer a una subred. Sin embargo, una red addressable no necesariamente tiene un puente. Esto es por ejemplo el caso de redes privadas (`192.168.48.0/255.255.255.0`...) o la banda ancha local (`127.0.0.0/255.255.255.0` o `::1/128`).

### VLAN

Muestra una lista de `VLAN` asociados con esta red IP y permite agregar nuevos.

### Direcciones IP

Lista las direcciones IP de esta red.

Puedes ordenar esta lista por número de IP haciendo clic en el enlace "IP Addresses" o por tipo de equipo haciendo clic en el enlace "Sort by Item Type". En este caso, tendrás una tabla por tipo de elemento.

## Historia

La pestaña *History* se utiliza para mostrar cualquier cambio realizado a un elemento. La siguiente información sobre los cambios está disponible:

* ID del cambio.
* Fecha y hora en que se hizo el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción fue realizada automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que se cambió.
* Descripción del cambio realizado.

La descripción del cambio representa either la diferencia entre el valor antiguo y el nuevo o la explicación de la acción realizada (Por ejemplo: Cambio de ubicación desde "HQ" a "Remote Office A").

!!! info
    Para los dropdowns o objetos con una relación padre/hijo, el cambio de un hijo aparecerá en la historia del elemento padre.

## Todas las Informaciones

Para un elemento, todas las informaciones se muestran en una página desde la pestaña *All*. Esto muestra todos los tableros de la forma de un objeto en una vista, uno debajo del otro.

## Dominios de Internet

**Redes de network**

Muestra una lista de nombres de redes para el dominio.

## Redes Wi-Fi

**TO BE DONE**

## Nombres de red

Un nombre de red es la identificación única de un dispositivo desde la perspectiva del punto de Internet.

Generalmente, un dispositivo se identifica con uno o más nombres particulares en la red. El servidor DNS resolverá este nombre para obtener una dirección IP. En el caso de que se utilicen tanto IPv4 como IPv6, este nombre devolverá dos direcciones IP: una en IPv4 y otra en IPv6. Esto es por lo que un nombre de red puede tener varias direcciones IP.

Un nombre de red está compuesto por un nombre que corresponde al etiqueta `FQDN` y uno o más direcciones IP.

El campo de red IP aparece para obtener información sobre las diferentes redes de IP disponibles. Esta información no se almacena en el nombre de la red porque puede tener varias direcciones IP y cada una puede pertenecer a varias redes de IP.

!!! info

    Cuando ingresar un nombre de red, se verifica la validez del nombre así como que de cada dirección IP. Si uno de estos elementos no es válido entonces se rechaza.

Para agregar una dirección IP a un nombre de red, haz clic en el botón * más en frente de los campos de entrada de la dirección IP. Para eliminar una dirección IP, simplemente elimina el contenido del campo de la dirección que deseas eliminar.

### Alias de red

Muestra una lista de alias para esta red y permite agregar nuevos ones.

Tradicionalmente, el nombre de la red es el utilizado por DNS para la resolución inversa de una dirección IP, mientras que los aliases corresponden a la etiqueta `CNAME` del nombre de la red.

De manera similar, el nombre del alias debe tener una etiqueta válida `FQDN`

## Historia

La pestaña *Historia* se utiliza para mostrar cualquier cambio realizado en un elemento. La siguiente información sobre los cambios está disponible:

* ID del cambio.
* Fecha y hora en que se hizo el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción fue automática (Por ejemplo: actualización de inventario automática).
* Campo que se cambió.
* Descripción del cambio realizado.

La descripción del cambio representa la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo ubicación: Cambio HQ a Remote Office A), o la explicación de la acción realizada (Por ejemplo, desinstalación de un software: "Gimp 2.0").

!!! info

    Para los dropdowns o objetos con una relación padre/hijo, se mostrará el cambio del hijo en la historia del elemento padre.

Para un artículo, toda la información se muestra en una sola página desde el * All*. Esto muestra todas las pestañas de la forma de un objeto en una vista, una debajo de la otra.