> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/network-equipments.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Equipos de red

Los equipos de red representan el hardware que gestiona, transmite y enruta la red entre varios otros equipos (computadoras, impresoras...).

Un equipo de red puede ser un conmutador (switch), un concentrador Ethernet (hub), un enrutador (router), un firewall o un punto de acceso WiFi.

Es posible utilizar [plantillas con equipos de red](broken://pages/urokXpwsBqN6OGeviODc).

!!! tip
    Tenga en cuenta que si modifica un campo manualmente, se considerará bloqueado. Esto evitará que sea modificado la próxima vez que se cargue el inventario automático.

    Para obtener más información, consulte [bloqueo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/broken-reference/README.md)

## Dispositivo de red

La pestaña de dispositivo de red incluye información básica sobre el material:

![module assets - Network device](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-04fee5c625085be31a71ede6190462923f18f19d%2Fnetwork-equipment.png?alt=media)

* Nombre
* [Posición en el centro de datos](https://help.glpi-project.org/glpi-12/tabs/common_fields/data_center_position.md)
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Grupo a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md)
* [Número de nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_username.md)
* [Nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_user.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Tipo de equipo de red](https://help.glpi-project.org/glpi-12/tabs/common_fields/asset_type.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Modelo](https://help.glpi-project.org/glpi-12/tabs/common_fields/model.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Red](https://help.glpi-project.org/glpi-12/tabs/common_fields/network.md)
* [UUID](https://help.glpi-project.org/glpi-12/tabs/common_fields/uuid.md)
* [Actualizar origen](https://help.glpi-project.org/glpi-12/tabs/common_fields/update_source.md)

Si su computadora ha sido inventariada por el inventario automático, puede encontrar información sobre el [GLPI Agent](https://glpi-agent.readthedocs.io/en/latest/)

* Agentes
* Dirección de contacto público
* Estado de los agentes
* Useragent
* Último contacto
* Solicitar inventario
* Etiqueta de inventario
* Última actualización del inventario

***

## Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Este se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir a Análisis de impacto</a>

***

## Sistemas operativos

Sistemas operativos incluye información sobre el SO de su máquina:

* Nombre
* Versión
* Arquitectura
* Service Pack
* Kernel
* Edición
* ID del producto
* Número de serie
* Compañía
* Propietario
* ID de host
* Fecha de instalación

<a href="https://help.glpi-project.org/glpi-12/tabs/operating_systems.md" class="button secondary">Ir a Sistemas operativos</a>

***

## Software

Enumera todo el software detectado durante el inventario y los agregados manualmente.

Es posible instalar (en el sentido lógico) software en un dispositivo de forma manual.

Para agregar nuevo software a la lista de aplicaciones, debe ir a la pestaña **`Assets`** *>* **`Software`**, la cual será visible desde la pestaña de software de los distintos elementos de la base instalada.

<a href="https://help.glpi-project.org/glpi-12/assets/softwares.md" class="button secondary">Ir a Software</a>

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

<a href="https://help.glpi-project.org/glpi-12/management/lines.md" class="button secondary">Ir a Líneas</a>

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

<a href="https://help.glpi-project.org/glpi-12/tabs/volume.md" class="button secondary">Ir a Volúmenes</a>

***

## Puertos de red

Esta pestaña permite administrar los puertos de red conectados a un equipo. La información que se puede ver es:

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

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/network-ports.md" class="button secondary">Ir a Puertos de red</a>

***

## Nombre de red

Los nombres de red se utilizan para organizar e identificar los dispositivos de red de una manera más estructurada. Por lo general, aparecen como una lista desplegable y son útiles para definir categorías o contextos de red específicos.

Los campos visibles son:

* Nombre de red
* Direcciones IP
* Redes IP

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/network_name.md" class="button secondary">Ir a Nombre de red</a>

***

## Sockets

Los sockets son la lista de sockets físicos presentes en el hardware. Estos sockets pueden ser Ethernet, USB, HDMI, etc. Esta información no puede ser devuelta por el inventario automático, por lo que debe agregarla manualmente.

Permite vincular el hardware mediante cables. El socket también está vinculado al objeto [cables](https://help.glpi-project.org/glpi-12/assets/cables.md)

<a href="https://help.glpi-project.org/glpi-12/tabs/sockets.md" class="button secondary">Ir a Sockets</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña "Gestión" en el formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Contratos

GLPI admite la gestión de contratos, para administrar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar los contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.
* Documentos

La pestaña [documento](https://help.glpi-project.org/glpi-12/management/documents.md) permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Base de conocimiento

Muestra una lista de todos los artículos de la base de conocimiento relacionados con el material.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

## Tickets

Ver todos los Tickets vinculados a la computadora

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Tickets</a>

***

## Problemas

Esta pestaña se refiere a todos los problemas relacionados con hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a Problemas</a>

***

## Cambios

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puede vincular un cambio directamente, puede hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puede crear un nuevo cambio desde esta página, el cual se vinculará al material que haya seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Proyectos

Esta pestaña enumera todos los proyectos vinculados al software. Aquí solo puede agregar un proyecto que ya exista. Para crear uno nuevo.

<a href="https://help.glpi-project.org/glpi-12/tools/projects.md" class="button secondary">Ir a Proyectos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Envía el archivo del objeto GLPI a otra URL de tu elección o genera un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Bloqueos

Los bloqueos se utilizan para evitar que un campo se modifique cuando se carga el inventario. Puedes bloquear o desbloquear los campos que desees en un objeto GLPI.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/locks.md" class="button secondary">Ir a Bloqueos</a>

***

## Notas

La nota te permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Reservas

La pestaña de reserva te permite reservar equipos, ver el programa de reservas o cancelar la posibilidad de reservar este equipo. De forma predeterminada, los equipos no se pueden reservar; primero debes autorizar esta acción manualmente.

<a href="https://help.glpi-project.org/glpi-12/tools/reservations.md" class="button secondary">Ir a Reservas</a>

***

## Certificados

Vincule un certificado a su registro. Puede administrar los certificados en **`Management`** > **`Certificates`**

<a href="https://help.glpi-project.org/glpi-12/management/certificates.md" class="button secondary">Ir a Certificados</a>

***

## Dominios

Puede adjuntar Dominios a su equipo. Los dominios también están vinculados a otros objetos, como registros, Problemas, etc.

<a href="https://help.glpi-project.org/glpi-12/management/domains.md" class="button secondary">Ir a Dominios</a>

***

## Aplicaciones

Las aplicaciones incluyen todas las aplicaciones de negocio administradas dentro de GLPI. Se pueden vincular a otro objeto de GLPI (computadora, aplicación, etc.) así como a otra aplicación.

<a href="https://help.glpi-project.org/glpi-12/management/appliance.md" class="button secondary">Ir a Aplicaciones</a>

***

## Información de importación

La información de importación es información que se carga y rige por las reglas de importación de equipos (administración > reglas > Reglas para importar y vincular equipos).

***

## Historial

La pestaña *History* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del Cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización de inventario automática).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *All*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---