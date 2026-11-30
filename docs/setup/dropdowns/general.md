# Índice completo de la documentación

Vease [llms.txt](https://help.glpi-project.org/llms.txt) para el índice completo de la documentación. Las versiones en formato Markdown de las páginas de documentación están disponibles agregando `.md` a los URLs de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/dropdowns/general.md). Los agentes también pueden buscar y leer esta documentación a través del servidor MCP.

## Común

### Lugares

La lista de lugares se organiza en una estructura de árbol. Cada lugar puede tener sub-locaciones (Lugar 1 > Sub-locación 1 > Sub-sub-locación 1). Puede ser delegado por entidad.

En el registro de un lugar, hay algunas informaciones sobre él incluyendo:

*   El lugar padre
*   Número de edificio
*   Número de sala
*   Coordenadas GPS (longitud, latitud, altura)
*   Dirección de la calle

Si permite que GLPI utilice su lugar, el mapa mostrado cuando se crea un nuevo lugar mostrará aproximadamente su ubicación para ayudar a asignar coordenadas GPS más fácilmente.

### Lugares

Muestra una lista de lugares que son hijos del lugar actual y ofrece la opción de agregar nuevos lugares hijos.

### Artículos

Muestra una lista de artículos que tienen este lugar asignado. Se puede filtrar esta lista por un tipo específico de artículo (Computadoras, Monitores, etc).

## Historia

La pestaña *History* se utiliza para mostrar cualquier cambio realizado en un artículo. La siguiente información sobre los cambios está disponible:

*   ID del cambio
*   Fecha y hora en que se hizo el cambio
*   Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción fue automática (Por ejemplo: actualización de inventario automática).
*   Campo que se cambió
*   Descripción del cambio realizado

La descripción del cambio representa la diferencia entre los valores antiguos y nuevos (Por ejemplo, con el campo "Lugar": Cambio HQ a Remote Office A), o la explicación de la acción realizada (Por ejemplo: desinstalación de un software: "Gimp 2.0").

!!! info

    Para los selectores o objetos con una relación de padre/ hijo, el cambio de un hijo aparecerá en la historia del elemento padre.


### Traducción

Esta pestaña se reserva para nombres y solo aparece si la traducción de los nombres de desplazamiento ha sido habilitada en la configuración general.

![Dropdown translation tab](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/SOgFSTf1ykALL72Q5w6c/dropdown_translation.png)

Esta pestaña lista todas las traducciones actuales del nombre de desplazamiento y permite agregar nuevas ones.

### Sockets

![image](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/wy4xNdBhq591TwKzq4o3/sockets_location.png)

Lista todos los sockets de red asignados a esta ubicación y permite agregar un nuevo uno. En este caso, cuando selecciona un socket en una conexión de red de un dispositivo, solo se muestran los sockets de red disponibles del dispositivo ubicación (y sus ubicaciones hijos) . La adición puede realizarse de manera única mediante la parte superior o múltiple mediante la parte inferior. Para agregar múltiples sockets, puedes prefixar el número del socket como se muestra en la captura de pantalla. Otra ejemplo: considerando los prefijos `bru`, `9` y `11`, el número del socket y `srv` el sufijo; los sockets de red creados se nombrarán: `bru09srv`, `bru10srv` y `bru11srv`.

## Todas las Informaciones

Para un elemento, todas las informaciones se muestran en una página desde la pestaña *All*. Esta muestra todos los tableros del formulario de objeto en una vista, uno debajo del otro.

## Estado de elementos

La lista de estados está organizada en una estructura de árbol. Cada estado puede tener sub-ubicaciones (Estado 1 > Sub-estado 1 > Sub-sub-estado 1). Puede ser delegado por entidad.

### Estados de elementos

Muestra una lista de estados que son hijos del estado actual y ofrece la opción de agregar nuevos estados hijos.

### Traducción

Esta pestaña se reserva para nombres y solo aparece si la traducción de los nombres de desplazamiento ha sido habilitada en la configuración general.

![Dropdown translation tab](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/SOgFSTf1ykALL72Q5w6c/dropdown_translation.png)

Esta pestaña lista todas las traducciones actuales del nombre de desplazamiento y permite agregar nuevas ones.

## Todas las Informaciones

Para un elemento, todas las informaciones se muestran en una página desde la pestaña *All*. Esta muestra todos los tableros del formulario de objeto en una vista, uno debajo del otro.

## Fabricantes

Esta lista es una lista plana de valores válidos para todas las entidades.

Este tipo de desplazamiento no se puede traducir.

### Listas negras

Esta lista es una lista plana de valores válidos para todas las entidades.

Incluye el valor que deseas negar y qué tipo negar (IP, MAC, número serial, UUID o correo electrónico). Las listas negras se utilizan para importaciones automáticas a través de un agente de inventario o por parte del receptor.

Este tipo de desplazamiento no se puede traducir.

### Historial

La tabla `*History` se utiliza para mostrar cualquier cambio realizado en un elemento. La siguiente información sobre los cambios está disponible:

*   ID del cambio (`*`)
*   Fecha y hora en que se realizó el cambio (`*`)
*   Usuario que realizó el cambio (`*`). Si este campo no está lleno, significa que la acción fue automática (Por ejemplo: actualización automática de inventario).
*   Campo que se cambió (`*`)
*   Descripción del cambio realizado (`*`)

La descripción del cambio representa tanto la diferencia entre el valor antiguo y el nuevo como la explicación de la acción realizada (Por ejemplo: "Cambio HQ a Remote Office A"). También puede representar una explicación de la acción realizada (Por ejemplo: "Desinstalación de software: 'Gimp 2.0'").

**{% hint style="info" %}**

Para los dropdowns o objetos con relación de padre/hijo, el cambio en un hijo se reflejará en la historia del elemento padre.

---

## Todas las Informaciones

Para un elemento, todas las informaciones se muestran en una sola página desde la tabla `*All*`. Esta muestra todas las tablas de la forma de objeto en una vista, una debajo de la otra.

---

**Contenido de correo electrónico negado**

Esta lista es una lista plana de valores válidos para todas las entidades.

Permite al receptor no importar un correo electrónico que contenga el texto definido. Esto puede permitir, entre otras cosas, luchar contra el spam en el caso de la autorización de creación de tickets para correos electrónicos anónimos.

Este tipo de dropdown no se puede traducir.

---

**Glosario**

*   **Ticket**: Ticket
*   **Entity / Entities**: Entidad / Entidades
*   **Asset / Assets**: Activo / Activos
*   **Profile / Profiles**: Perfil / Perfiles
*   **Knowledge base**: Base de conocimiento
*   **Business rules**: Reglas de negocio
*   **Change / Problem / Incident**: Cambio / Problema / Incidente