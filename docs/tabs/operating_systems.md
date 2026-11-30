[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tabs/operating_systems.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
![operating systems view](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/yYTrE4UFpk6ECd5nrSJ4/operating-systems-view.png)Sistemas operativos


# 

## Nombre

Esta información se actualiza automáticamente mediante el inventario. Puede añadirla/modificarla manualmente si es necesario.

* Para crear un nombre, haga clic **+**
* Ingrese **Nombre**
* Introduzca un comentario (opcional)
`+ Add`Haz clic * **** para guardar tu sistema operativo
* Ahora, puede seleccionar su sistema operativo en la lista desplegable.

| SO      | CLI                                                                                            |
| ------- | ---------------------------------------------------------------------------------------------- |
<blockquote> Windows <p> <code></code></p>Obtener instancia CIM - Clase Win32\</blockquote>Sistema operativo||_ |
<blockquote> Linux   <p> <code></code></p>cat /etc/issue</blockquote>||                                    |
<blockquote> MAC     <p> <code></code></p>MacOSX está codificado directamente en el código del agente de GLPI.</blockquote>||       |

***

## Arquitectura

Identifica la arquitectura de la máquina referenciada (32 o 64 bits, ARM, etc.). Esta información puede proporcionarse automáticamente a través del inventario automático o puede añadirse manualmente.

* Para crear una arquitectura, haga clic **+**
* Ingrese **Nombre**
* Introduzca un comentario (opcional)
`+ Add`Haz clic * **** para guardar su arquitectura
* Ahora, puede seleccionar su sistema operativo en la lista desplegable.

| SO      | CLI                                                                                            |
| ------- | ---------------------------------------------------------------------------------------------- |
<blockquote> Windows <p> <code></code></p>Obtener instancia CIM - Clase Win32\</blockquote>Sistema operativo||_ |
<blockquote> Linux   <p> <code></code></p>uname -m</blockquote>||                                          |
<blockquote> MAC     <p> <code></code></p>uname -m</blockquote>||                                          |

***

## Kernel

Es la versión del kernel. Esta información puede actualizarse automáticamente o puede añadirse manualmente.

* Para crear un Kernel, haga clic **+**
* Ingrese **Nombre** (la versión)
* Introduzca un comentario (opcional)
* En el campo de Kernel, seleccione el que mejor se adapte a sus necesidades.
  * Si no hay coincidencias, haga clic en el **i**
`+ Add`Haz clic   * ****
  * Ingrese el nombre que desee
`+ Add`Haz clic   * ****
`Computer`Regresar a `Operating systems`  *  > **** y repita el paso anterior para crear su kernel
`+ Add`Haz clic * **** para guardar su arquitectura
* Ahora, puede seleccionarlo en la lista desplegable.

| SO      | CLI                                                                                            |
| ------- | ---------------------------------------------------------------------------------------------- |
<blockquote> Windows <p> <code></code></p>Obtener instancia CIM - Clase Win32\</blockquote>Sistema operativo||_ |
<blockquote> Linux   <p> <code></code></p>uname -r</blockquote>||                                          |
<blockquote> MAC     <p> <code></code></p>uname -r</blockquote>||                                          |

***

## ID del producto

Se refiere al número de serie del sistema operativo. Esta información se puede acceder a través de:

| SO      | CLI                                                 |
| ------- | --------------------------------------------------- |
| Windows | Obtener instancia CIM - Clase Win32_Sistema operativo |
`/etc/sysconfig/rhn/systemid` Linux   | |                       |
| MAC     | No hay información                                      |

***

## Compañía

Si una empresa ha sido registrada, este campo se refiere a ella. Esta información puede proporcionarse automáticamente a través del inventario automático o puede añadirse manualmente.

| SO      | CLI                                                                                            |
| ------- | ---------------------------------------------------------------------------------------------- |
<blockquote> Windows <p> <code></code></p>Obtener instancia de CIM - Clase Win32\</blockquote>Sistema operativo||_ |
<blockquote> Linux   <p> </p></blockquote>No hay información||                                                 |
<blockquote> MAC     <p> </p></blockquote>No hay información||                                                 |

***

## Versión

Este campo hace referencia a la versión del sistema operativo (22.04.4 LTS Jammy Jellyfish, 22H2, etc.). Este campo puede actualizarse automáticamente mediante el inventario. Puede crear una versión si desea personalizar este campo:

* Para crear una versión, haga clic en **+**
* Introduzca **Nombre**
* Introduzca **Comentario** (opcional)
`+ Add`Haz clic * ****
* Seleccione ahora la versión que desee utilizando el menú desplegable.

***

## Paquete de servicio

El paquete de servicio es el paquete del sistema operativo instalado en la máquina (generalmente para Windows). Esta información puede proporcionarse automáticamente a través del inventario automático o puede añadirse manualmente.

* Para crear un paquete de servicio, haga clic en **+**
* Introduzca **Nombre**
* Introduzca **Comentario** (opcional)
`+ Add`Haz clic * ****
* Seleccione ahora el paquete de servicio que desea, utilizando el menú desplegable.

***

## Edición

Este campo se utilizaba anteriormente para indicar la edición del sistema operativo, pero ahora se indica en el campo de nombre.

Esta información se puede proporcionar automáticamente a través del inventario automático o se puede agregar manualmente.

* Para crear una edición, haga clic en **+**
* Introduzca **Nombre**
* Introduzca **Comentario** (opcional)
`+ Add`Haz clic * ****
* Seleccione ahora la edición que desee utilizando el menú desplegable.

***

## Número de serie

Generalmente, en Windows, este campo hace referencia a [Clave del producto del cliente](https://learn.microsoft.com/en-us/windows-server/get-started/kms-client-activation-keys) instalado en la máquina. Esto no es la licencia del sistema operativo, sino una clave genérica para la edición del sistema operativo (Windows Pro 11, Windows Server 2022 Datacenter, etc.). Esta información se actualiza automáticamente, pero también puede añadirse/modificarse manualmente.

***

## Propietario

El campo indica al propietario del permiso. Esta información se puede actualizar automáticamente o añadir manualmente.

| SO      | CLI                                                                                            |
| ------- | ---------------------------------------------------------------------------------------------- |
<blockquote> Windows <p> <code></code></p>Obtener instancia de CIM – Clase Win32\</blockquote>Sistema operativo||_ |
<blockquote> Linux   <p> </p></blockquote>No hay información||                                                 |
<blockquote> MAC     <p> </p></blockquote>No hay información||                                                 |

`hostid`**

## ID del host

Normalmente, en Linux, HostID permite a los administradores asociarlo con licencias de software o realizar operaciones específicas del sistema. Esta información se actualiza automáticamente, pero también se puede agregar manualmente. Puede encontrar esta información con * comando en el sistema Linux.