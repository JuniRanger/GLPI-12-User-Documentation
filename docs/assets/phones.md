> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/phones.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Teléfonos

Los teléfonos se pueden registrar manualmente o cargar mediante el agente de Android (ningún agente es compatible actualmente con dispositivos iPadOS/iOS).

!!! tip
    Tenga en cuenta que si modifica un campo manualmente, se considerará bloqueado. Esto evitará que sea modificado la próxima vez que se cargue el inventario automático.

    Para obtener más información, consulte [bloqueo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/broken-reference/README.md)

![module assets - global view Phones](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-4e6d092227e32fb5a8424d29069678d3b511914f%2Fphone.png?alt=media)

En un formulario de teléfono, está disponible la siguiente información:

* Nombre
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Grupo a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md)
* [Número de nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_username.md)
* [Nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_user.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Tipo de teléfono](https://github.com/glpi-network/gitbook/blob/develop/manual/tabs/common_fields/phone_type.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Modelo](https://help.glpi-project.org/glpi-12/tabs/common_fields/model.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Tipo de gestión](https://help.glpi-project.org/glpi-12/tabs/common_fields/management_type.md)
* [UUID](https://help.glpi-project.org/glpi-12/tabs/common_fields/uuid.md)
* [Marca](https://github.com/glpi-network/gitbook/blob/develop/manual/tabs/common_fields/brand.md)
* [Número de líneas](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/tabs/common_fields/number_of_lines.md)
* [Actualizar origen](https://help.glpi-project.org/glpi-12/tabs/common_fields/update_source.md)
* [Puertos](https://help.glpi-project.org/glpi-12/tabs/common_fields/ports.md)

***

## Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura que muestra las dependencias e impactos en caso de pérdida de equipos. Este se puede guardar y exportar.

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
* ID de producto
* Número de serie
* Empresa
* Propietario
* Host ID
* Fecha de instalación

<a href="https://help.glpi-project.org/glpi-12/tabs/operating_systems.md" class="button secondary">Ir a Sistemas operativos</a>

***

## Software

Enumera todo el software encontrado durante el inventario y aquellos agregados manualmente.

Es posible instalar (en el sentido lógico) software en un dispositivo de forma manual.

Para agregar nuevo software a la lista de aplicaciones, debe ir a la pestaña **`Assets`** *>* **`Software`**, la cual será visible desde la pestaña de software de los distintos elementos del parque informático.

<a href="https://help.glpi-project.org/glpi-12/assets/softwares.md" class="button secondary">Ir a Software</a>

***

## Componentes

Esta pestaña enumera los componentes de la PC:

* BIOS
* Procesador
* Memoria
* Disco duro
* Tarjeta de red
* Unidad de disco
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
* Inventario automático (Sí/No)
* partición
* Punto de montaje
* Sistema de archivos
* Tamaño global
* Tamaño libre
* Porcentaje libre
* Cifrado (si el disco está cifrado, se mostrará un candado)

<a href="https://help.glpi-project.org/glpi-12/tabs/volume.md" class="button secondary">Ir a Volúmenes</a>

***

## Conexiones

Las conexiones son todo el otro hardware conectado a la máquina:

* [Dispositivo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/devices.md)
* [Monitor](https://help.glpi-project.org/glpi-12/assets/monitors.md)
* [Teléfono](https://help.glpi-project.org/glpi-12/assets/phones.md)
* [Impresoras](https://help.glpi-project.org/glpi-12/assets/printers.md)

Estos elementos pueden actualizarse mediante el inventario automático, pero también puedes conectarlos manualmente.

<a href="https://help.glpi-project.org/glpi-12/tabs/connections.md" class="button secondary">Ir a Conexiones</a>

***

## Puertos de red

Esta pestaña permite administrar los puertos de red conectados a un equipo. La información que se puede ver es:

* Nombre
* Número de puerto
* MTU
* Velocidad
* Estado interno
* Último Cambio
* Número de bytes de E/S
* Número de errores de E/S
* Dúplex
* VLAN
* Conectado a
* Conexión
* Eliminado

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/network-ports.md" class="button secondary">Ir a Puertos de red</a>

***

## Sockets

Los sockets son la lista de sockets físicos presentes en el hardware. Estos sockets pueden ser Ethernet, USB, HDMI, etc. Esta información no puede ser devuelta por el inventario automático, por lo que debe agregarla manualmente.

Permite vincular el hardware mediante cables. El socket también está vinculado al objeto [cables](https://help.glpi-project.org/glpi-12/assets/cables.md)

<a href="https://help.glpi-project.org/glpi-12/tabs/sockets.md" class="button secondary">Ir a Sockets</a>

***

## Gestión remota

La gestión remota se utiliza para hacer referencia al software de acceso remoto instalado en el teléfono, como Teamviewer, Anydesk, etc. Es posible agregar software manualmente si es necesario, pero la información se puede retroalimentar a través del inventario automático.

<a href="https://help.glpi-project.org/glpi-12/tabs/remote-management.md" class="button secondary">Ir a Gestión remota</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña "Gestión" del formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Contracts

GLPI admite la gestión de contratos, para administrar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar los contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.
* Documents

La pestaña [document](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documents

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Antiviruses

Antiviruses enumera todos los programas antivirus detectados en el teléfono.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/antivirus.md" class="button secondary">Ir a Antivirus</a>

***

## Base de conocimiento

Enumera todos los artículos de la base de conocimiento relacionados con el material.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a la Base de conocimiento</a>

***

## Tickets

Ver todos los tickets vinculados a la computadora

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a los Tickets</a>

***

## Problemas

Esta pestaña se refiere a todos los problemas relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a los Problemas</a>

***

## Cambios

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puedes vincular un cambio directamente, puedes hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puedes crear un nuevo cambio desde esta página, el cual se vinculará al material que hayas seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Proyectos

Esta pestaña enumera todos los proyectos vinculados al software. Aquí solo puedes agregar un proyecto que ya exista. Para crear uno nuevo.

<a href="https://help.glpi-project.org/glpi-12/tools/projects.md" class="button secondary">Ir a Proyectos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo de objeto de GLPI a otra URL de tu elección, o generar un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Certificados

Vincula un certificado a tu registro. Puedes administrar los certificados en **`Management`** > **`Certificates`**

<a href="https://help.glpi-project.org/glpi-12/management/certificates.md" class="button secondary">Ir a Certificados</a>

***

## Notas

Una nota te permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Reservas

La pestaña de reservas te permite reservar equipo, ver el programa de reservas o cancelar la posibilidad de reservar este equipo. De forma predeterminada, el equipo no se puede reservar; primero debes autorizar esta acción manualmente.

<a href="https://help.glpi-project.org/glpi-12/tools/reservations.md" class="button secondary">Ir a Reservas</a>

***

## Dominios

Puedes adjuntar dominios a tu computadora. Los dominios también están vinculados a otros objetos como registros, problemas, etc.

<a href="https://help.glpi-project.org/glpi-12/management/domains.md" class="button secondary">Ir a Dominios</a>

***

## Aplicaciones

Las aplicaciones incluyen todas las aplicaciones de negocio gestionadas dentro de GLPI. Pueden vincularse a otro objeto de GLPI (computadora, aplicación, etc.) así como a otra aplicación.

<a href="https://help.glpi-project.org/glpi-12/management/appliance.md" class="button secondary">Ir a Aplicaciones</a>

***

## Información de importación

La información de importación es aquella que se carga y se rige por las reglas de importación de equipos (administración > reglas > Reglas para la importación y vinculación de equipos)

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está relleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un ítem, toda la información se muestra en una página desde la pestaña *All*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

***


---