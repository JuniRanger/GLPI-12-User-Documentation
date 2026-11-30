> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](printers.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Impresoras

Las impresoras se pueden agregar mediante el descubrimiento SNMP o manualmente. Se puede ingresar cierta información, como el nivel de tinta o el contador de páginas.

!!! info
    Tenga en cuenta que esto depende del fabricante y de la información que la impresora sea capaz de recuperar.

!!! tip
    Para inventariar sus impresoras, hay un procedimiento disponible

    <a href="https://help.glpi-project.org/tutorials/inventory/snmp_inventory" class="button secondary" data-icon="print">Inventariar impresoras y equipos de red</a>

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-d320551be9b9dc3f976c092785d199f4b18a25e1%2Fprinter%20(1).png?alt=media" alt=""><figcaption><p>Vista de impresora</p></figcaption></figure>

En un formulario de impresora, está disponible la siguiente información:

!!! info
    Es posible utilizar [plantillas con impresoras](../overview/template-management-in-glpi.md).

!!! tip
    Tenga en cuenta que si modifica un campo manualmente, se considerará bloqueado. Esto evitará que sea modificado la próxima vez que se cargue el inventario automático.

    Para obtener más información, consulte [bloqueo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/broken-reference/README.md)

* Nombre
* [Ubicación](../tabs/common_fields/location.md)
* [Técnico a cargo](../tabs/common_fields/technician_in_charge.md)
* [Grupo a cargo](../tabs/common_fields/group_in_charge.md)
* [Número de nombre de usuario alternativo](../tabs/common_fields/alternate_username.md)
* [Nombre de usuario alternativo](../tabs/common_fields/alternate_user.md)
* [Sysdescr](../tabs/common_fields/sysdescr.md)
* [Usuario](../tabs/common_fields/user.md)
* [Grupo](../tabs/common_fields/group.md)
* [Comentarios](../tabs/common_fields/comments.md)
* [Estado](../tabs/common_fields/status.md)
* [Tipo de impresora](../tabs/common_fields/asset_type.md)
* [Fabricante](../tabs/common_fields/manufacturer.md)
* [Modelo](../tabs/common_fields/model.md)
* [Número de serie](../tabs/common_fields/serial_number.md)
* [Número de inventario](../tabs/common_fields/inventory_number.md)
* [Credenciales SNMP](../tabs/common_fields/snmp_credentials.md)
* [Tipo de gestión](../tabs/common_fields/management_type.md)
* [Red](../tabs/common_fields/network.md)
* [UUID](../tabs/common_fields/uuid.md)
* [Fuente de actualización](../tabs/common_fields/update_source.md)
* [Memoria](../tabs/common_fields/uuid.md)

***

## Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Este se puede guardar y exportar

<a href="../../tabs/impact_analysis.md" class="button secondary">Ir a Análisis de impacto</a>

***

## Sistemas operativos

Los sistemas operativos incluyen información sobre el SO de su máquina:

* Nombre
* Versión
* Arquitectura
* Service Pack
* Kernel
* Edición
* ID de producto
* Número de serie
* Compañía
* Propietario
* ID de host
* Fecha de instalación

<a href="../../assets/tabs/os.md" class="button secondary">Ir a Sistemas operativos</a>

***

## Software

Enumera todo el software detectado durante el inventario y el añadido manualmente

Es posible instalar (en el sentido lógico) software en un dispositivo de forma manual.

Para agregar nuevo software a la lista de aplicaciones, debe ir a la pestaña **`Assets`** *>* **`Software`**, la cual será visible desde la pestaña de software de los distintos elementos de la base instalada.

<a href="../../assets/softwares.md" class="button secondary">Ir a Software</a>

***

## Cartuchos

Los cartuchos hacen referencia a los cartuchos de tinta de la impresora. Se pueden enviar a través de la interfaz SNMP o de forma manual. Si son reportados por el inventario, también se indicará el nivel de tinta.

<a href="../../assets/cartridges.md" class="button secondary">Ir a Cartuchos</a>

***

## Contadores de páginas

Si la impresora lo permite (esto depende de la información que el fabricante autorice), se puede reducir el número de impresiones. Si la impresora lo permite (esto depende de la información que el fabricante autorice), se puede reducir el número de impresiones. Hay un filtro disponible para ver los últimos 7 o 30 días, el último año, etc., o para ver las impresiones diarias, semanales, etc. También puede comparar el número de impresiones con otra impresora.

***

## Componentes

Esta pestaña enumera los componentes de la PC:

* BIOS
* Procesador
* Memoria
* Disco duro
* Tarjeta de red
* Unidad
* Batería
* Tarjeta gráfica
* Tarjeta de sonido
* Controlador

Cada elemento tiene su [propia información](broken://pages/f806eccada9e25843aa6235c8f5a31c7c119e7f8) (nombre, modelo, marca, capacidad de memoria, número de núcleos/hilos, etc.).

<a href="broken://pages/f806eccada9e25843aa6235c8f5a31c7c119e7f8" class="button secondary">Ir a Componentes</a>

***

## Líneas

Puede agregar líneas telefónicas creadas en Líneas

<a href="../../management/lines.md" class="button secondary">Ir a Líneas</a>

***

## Volúmenes

Resume todos los volúmenes presentes (disco duro, DVD), así como las particiones presentes en la estación de trabajo (pueden aparecer discos virtuales como Google Cloud si están instalados como unidad de red).

* Nombre
* Inventario automático (Sí / No)
* partición
* Punto de montaje
* Sistema de archivos
* Tamaño global
* Tamaño libre
* Porcentaje libre
* Cifrado (si el disco está cifrado, se mostrará un candado)

<a href="../../tabs/volume.md" class="button secondary">Ir a Volúmenes</a>

***

## Conexiones

Las conexiones son todos los demás dispositivos de hardware conectados a la máquina:

* [Dispositivo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/devices.md)
* [Monitor](monitors.md)
* [Teléfono](phones.md)
* [Impresoras](printers.md)

Estos elementos se pueden actualizar mediante el inventario automático, pero también puede conectarlos manualmente.

<a href="../../tabs/connections.md" class="button secondary">Ir a Conexiones</a>

***

## Puertos de red

Esta pestaña permite administrar los puertos de red asociados a un equipo. La información que se puede ver es:

* Nombre
* Número de puerto
* MTU
* Velocidad
* Estado interno
* Último cambio
* Número de bytes de E/S
* Número de errores de E/S
* Dúplex
* VLAN
* Conectado a
* Conexión
* Eliminado

<a href="../../assets/tabs/network-ports.md" class="button secondary">Ir a Puertos de red</a>

***

## Sockets

Los sockets son la lista de sockets físicos presentes en el hardware. Estos sockets pueden ser Ethernet, USB, HDMI, etc. Esta información no puede ser devuelta por el inventario automático, por lo que debe agregarla manualmente.

Permite vincular el hardware mediante cables. El socket también está vinculado al objeto [cables](cables.md)

<a href="../../tabs/sockets.md" class="button secondary">Ir a Sockets</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña "Gestión" en el formulario de la computadora.

<a href="../../tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de administrar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar los contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.
* Documentos

La pestaña [documento](../management/documents.md) permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="../../tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="../../tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Base de conocimiento

Enumera todos los artículos de la base de conocimiento relacionados con el material.

<a href="../../tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

## Tickets

Ver todos los Ticket vinculados a la computadora

<a href="../../tabs/tickets-list.md" class="button secondary">Ir a Ticket</a>

***

## Problema

Esta pestaña se refiere a todos los problemas relacionados con hardware. Los problemas también se pueden vincular a ticket, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="../../tabs/problems.md" class="button secondary">Ir a Problema</a>

***

## Cambio

Cambios lista todos los cambios relacionados con un material. Desde esta pestaña no puede vincular un cambio directamente, puede hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puede crear un nuevo cambio desde esta página, el cual se vinculará al material que haya seleccionado.

<a href="../../tabs/changes.md" class="button secondary">Ir a Cambio</a>

***

## Proyectos

Esta pestaña lista todos los proyectos vinculados al software. Aquí solo puede agregar un proyecto que ya exista. Para crear uno nuevo.

<a href="../../tools/projects.md" class="button secondary">Ir a Proyectos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo de objeto de GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

<a href="../../assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Bloqueos

Los bloqueos se utilizan para evitar que un campo sea modificado cuando se carga el inventario. Puede bloquear/desbloquear los campos que desee en un objeto de GLPI.

<a href="../../assets/tabs/locks.md" class="button secondary">Ir a Bloqueos</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Reservas

La pestaña de reserva le permite reservar equipos, ver el calendario de reservas o cancelar la posibilidad de reservar este equipo. De manera predeterminada, los equipos no se pueden reservar; primero debe autorizar esta acción manualmente.

<a href="../../tools/reservations.md" class="button secondary">Ir a Reservas</a>

***

## Certificados

Vincule un certificado a su registro. Puede administrar los certificados en **`Management`** > **`Certificates`**

<a href="../../management/certificates.md" class="button secondary">Ir a Certificados</a>

***

## Dominios

Puede adjuntar Dominios a su equipo. Los dominios también están vinculados a otros objetos, tales como registros, Problema, etc.

<a href="../../management/domains.md" class="button secondary">Ir a Dominios</a>

***

## Aplicaciones

Las aplicaciones incluyen todas las aplicaciones de negocio administradas dentro de GLPI. Se pueden vincular a otro objeto de GLPI (computadora, aplicación, etc.) así como a otra aplicación.

<a href="../../management/appliance.md" class="button secondary">Ir a Aplicaciones</a>

***

## Información de importación

La información de importación es aquella que se carga y rige por las reglas de importación de equipos (administración > reglas > Reglas para importar y vincular equipos).

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***

## Las diferentes acciones

Los equipos de red no tienen acciones específicas; consulte las [acciones comunes](broken://pages/8s67KBFiY7UGQxBoU7a3).


---