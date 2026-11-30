> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/computers.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Computadoras

Cada computadora tiene su propia información y hardware relacionado (monitor, componentes, etc.). Toda esta información se divide en pestañas. Puede encontrar sus computadoras en **Activos > Computadoras**:

!!! tip
    Tenga en cuenta que si modifica un campo manualmente, se considerará bloqueado. Esto evitará que se modifique la próxima vez que se cargue el inventario automático.

    Para obtener más información, consulte [bloqueo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/broken-reference/README.md)

## Computadora

La pestaña Computadora incluye información básica sobre la máquina:

![module assets - computer](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-573f6a687a9da099f14d5326c56181797ec0cead%2Fcomputer.png?alt=media)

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
* [Tipo de computadora](https://help.glpi-project.org/glpi-12/tabs/common_fields/asset_type.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Modelo](https://help.glpi-project.org/glpi-12/tabs/common_fields/model.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Red](https://help.glpi-project.org/glpi-12/tabs/common_fields/network.md)
* [UUID](https://help.glpi-project.org/glpi-12/tabs/common_fields/uuid.md)
* [Fuente de actualización](https://help.glpi-project.org/glpi-12/tabs/common_fields/update_source.md)

Si su computadora ha sido inventariada por el inventario automático, puede encontrar información sobre el [GLPI Agent](https://glpi-agent.readthedocs.io/en/latest/)

* Agentes
* Dirección de contacto público
* Estado de los agentes
* Agente de usuario
* Último contacto
* Solicitar inventario
* Etiqueta de inventario
* Última actualización del inventario

***

## Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Este se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir al Análisis de impacto</a>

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
* ID de host
* Fecha de instalación

<a href="https://help.glpi-project.org/glpi-12/tabs/operating_systems.md" class="button secondary">Ir a Sistemas operativos</a>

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
* Partición
* Punto de montaje
* Sistema de archivos
* Tamaño global
* Tamaño libre
* Porcentaje libre
* Cifrado (si el disco está cifrado, se mostrará un candado)

<a href="https://help.glpi-project.org/glpi-12/tabs/volume.md" class="button secondary">Ir a Volúmenes</a>

***

## Software

Enumera todo el software detectado durante el inventario y los agregados manualmente

Es posible instalar (en el sentido lógico) software en una PC de forma manual.

Para agregar nuevo software a la lista de aplicaciones, debe ir a la pestaña Activos > Software, que luego será visible desde la pestaña de software de los distintos elementos de la base instalada.

<a href="https://help.glpi-project.org/glpi-12/tabs/software.md" class="button secondary">Ir a Software</a>

***

## Conexiones

Las conexiones son todo el otro hardware conectado a la máquina:

* [Dispositivo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/devices.md)
* [Monitor](https://help.glpi-project.org/glpi-12/assets/monitors.md)
* [Teléfono](https://help.glpi-project.org/glpi-12/assets/phones.md)
* [Printers](https://help.glpi-project.org/glpi-12/assets/printers.md)

Estos elementos pueden ser actualizados por el inventario automático, pero también puede conectarlos manualmente.

<a href="https://help.glpi-project.org/glpi-12/tabs/connections.md" class="button secondary">Ir a Conexiones</a>

***

## Puertos de red

Esta pestaña permite administrar los puertos de red asociados a un equipo. La información que se puede ver es:

* Nombre
* Número de puerto
* MTU
* Velocidad
* Estado interno
* Cambio / Problema / Incidente último
* Número de bytes de E/S
* Número de errores de E/S
* Dúplex
* VLAN
* Conectado a
* Conexión
* Eliminado

<a href="https://help.glpi-project.org/glpi-12/tabs/network_ports.md" class="button secondary">Ir a Puertos de red</a>

***

## Sockets

Los sockets son la lista de sockets físicos presentes en el hardware. Estos sockets pueden ser Ethernet, USB, HDMI, etc. Esta información no puede ser devuelta por el inventario automático, por lo que debe agregarla manualmente.

Permite conectar el hardware mediante cables. El socket también está vinculado al objeto [cables](https://help.glpi-project.org/glpi-12/assets/cables.md)

<a href="https://help.glpi-project.org/glpi-12/tabs/sockets.md" class="button secondary">Ir a Sockets</a>

***

## Gestión remota

La gestión remota se utiliza para hacer referencia al software de acceso remoto instalado en la estación de trabajo, como Teamviewer, Anydesk, etc. Es posible agregar software manualmente si es necesario, pero la información se puede retroalimentar a través del inventario automático.

<a href="https://help.glpi-project.org/glpi-12/tabs/remote-management.md" class="button secondary">Ir a Gestión remota</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña 'Gestión' del formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Gestión</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de administrar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.
* Documentos

La pestaña de [documento](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Virtualización

Virtualización enumera todas las máquinas virtuales presentes en la computadora. Dependiendo de la configuración, es posible crear una computadora nueva para cada máquina virtual encontrada o hacer referencia a las máquinas virtuales en esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/virtualization.md" class="button secondary">Ir a Virtualización</a>

***

## Antivirus

Antivirus enumera todos los programas antivirus detectados en la computadora. Para Windows, debe ser detectado en el Centro de seguridad de Windows para poder aparecer en esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/antivirus.md" class="button secondary">Ir a Antivirus</a>

***

## Base de conocimiento

Muestra una lista de todos los artículos de la base de conocimiento relacionados con el material.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

## Tickets

Ver todos los tickets vinculados a la computadora

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Ticket</a>

***

## Problemas

Esta pestaña hace referencia a todos los problemas relacionados con el hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a Problema</a>

***

## Cambios

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puedes vincular un cambio directamente, puedes hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puedes crear un nuevo cambio desde esta página, el cual se vinculará al material que hayas seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Envía el archivo de objeto de GLPI a otra URL de tu elección, o genera un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Certificados

Vincula un certificado a tu registro. Puedes administrar los certificados en **`Management`** > **`Certificates`**

<a href="https://help.glpi-project.org/glpi-12/management/certificates.md" class="button secondary">Ir a Certificados</a>

***

## Bloqueos

Los bloqueos se utilizan para evitar que un campo sea modificado cuando se carga el inventario. Puedes bloquear o desbloquear los campos que desees en un objeto de GLPI.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/locks.md" class="button secondary">Ir a Bloqueos</a>

***

## Notas

La nota te permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Reservas

La pestaña de reservas te permite reservar equipos, ver el calendario de reservas o cancelar la posibilidad de reservar este equipo. De forma predeterminada, los equipos no se pueden reservar; primero debes autorizar esta acción manualmente.

<a href="https://help.glpi-project.org/glpi-12/tools/reservations.md" class="button secondary">Ir a Reservas</a>

***

## Dominios

Puede adjuntar dominios a su computadora. Los dominios también están vinculados a otros objetos, como registros, Problemas, etc.

<a href="https://help.glpi-project.org/glpi-12/management/domains.md" class="button secondary">Ir a Dominios</a>

***

## Aplicaciones

Las aplicaciones incluyen todas las aplicaciones de negocio administradas dentro de GLPI. Se pueden vincular a otro objeto de GLPI (computadora, aplicación, etc.), así como a otra aplicación.

<a href="https://help.glpi-project.org/glpi-12/management/appliance.md" class="button secondary">Ir a Aplicaciones</a>

***

## Bases de datos

Las bases de datos enumeran las bases de datos descubiertas mediante inventario automático y aquellas ingresadas manualmente.

<a href="https://help.glpi-project.org/glpi-12/management/databases.md" class="button secondary">Ir a Bases de datos</a>

***

## Importar información

La información de importación es aquella que se carga y se rige por las reglas de negocio de importación de equipos (**`Administration`** > **`Rules`** > **`Rules for import and link equipments`**)

***

## Historial

La pestaña *History* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *All*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---