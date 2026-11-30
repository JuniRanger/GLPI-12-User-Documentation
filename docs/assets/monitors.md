> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/monitors.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Monitores

Cada monitor tiene su propia información (conexiones, contratos, puertos de red, etc.). Toda esta información está dividida en pestañas. Puede encontrar sus equipos en **`Assets`** > **`Monitors`**:

![module assets - monitor](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-cfe37eb069b7b8d0bf54865005a7c6cce705c52a%2Fmonitor.png?alt=media)

!!! tip
    Tenga en cuenta que si modifica un campo manualmente, se considerará bloqueado. Esto evitará que sea modificado la próxima vez que se cargue el inventario automático.

    Para obtener más información, consulte [bloqueo](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/broken-reference/README.md)

En un formulario de visualización, está disponible la siguiente información:

* Nombre
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Grupo a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md)
* [Número de nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_username.md)
* [Nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_user.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md)
* Tamaño
* [UUID](https://help.glpi-project.org/glpi-12/tabs/common_fields/uuid.md)
* [Origen de actualización](https://help.glpi-project.org/glpi-12/tabs/common_fields/update_source.md)
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Tipo de monitor](https://help.glpi-project.org/glpi-12/tabs/common_fields/asset_type.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Modelo](https://help.glpi-project.org/glpi-12/tabs/common_fields/model.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Red](https://help.glpi-project.org/glpi-12/tabs/common_fields/network.md)
* [Tipo de gestión](https://help.glpi-project.org/glpi-12/tabs/common_fields/management_type.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* [Puertos](https://help.glpi-project.org/glpi-12/tabs/common_fields/ports.md)

**Tipo de gestión:**

Es posible gestionar las pantallas de forma unitaria o global.

La gestión unitaria corresponde a una pantalla por computadora, mientras que la gestión global convierte a la impresora en un elemento virtual global que se conectará a varias computadoras.

La gestión global permite limitar la cantidad de elementos a gestionar cuando estos elementos no son un dato estratégico en la gestión de Activos.

Es posible utilizar [plantillas con pantallas](broken://pages/urokXpwsBqN6OGeviODc).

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
* ID de producto
* Número de serie
* Empresa
* Propietario
* ID de host
* Fecha de instalación

<a href="https://help.glpi-project.org/glpi-12/tabs/operating_systems.md" class="button secondary">Ir a Sistemas operativos</a>

***

## Software

Muestra una lista de todo el software detectado durante el inventario y el añadido manualmente.

Es posible instalar (en sentido lógico) software en una PC de forma manual.

Para agregar nuevo software a la lista de aplicaciones, debe ir a la pestaña Activos > Software, la cual será visible desde la pestaña de software de los diversos elementos de la base instalada.

<a href="https://help.glpi-project.org/glpi-12/tabs/software.md" class="button secondary">Ir a Software</a>

***

## Conexiones

Las conexiones son todos los demás elementos de hardware conectados a la máquina:

* [Computadora](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/assets/computer.md)
* Otro activo que haya creado

Estos elementos se pueden actualizar mediante el inventario automático, pero también puede conectarlos manualmente.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/connexions.md" class="button secondary">Ir a Conexiones</a>

***

## Puertos de red

Esta pestaña permite gestionar los puertos de red vinculados a un equipo. La información que se puede visualizar es:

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

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña 'Gestión' en el formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Gestión</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de administrar tipos de contrato como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* realizar un inventario de todos los contratos relacionados con los Activos de la organización
* integrar los contratos en la gestión financiera de GLPI
* anticipar y realizar el seguimiento de la renovación de contratos.

<a href="https://help.glpi-project.org/glpi-12/management/contract.md" class="button secondary">Ir a Contratos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Base de conocimiento

Enumera todos los artículos de la base de conocimiento relacionados con el material.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

## Tickets

Ver todos los Ticket vinculados al elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Ticket</a>

***

## Problemas

Esta pestaña se refiere a todos los problemas relacionados con hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a Problemas</a>

***

## Cambios

Cambios enumera todos los cambios relacionados con un material. Desde esta pestaña, no puede vincular un cambio directamente, puede hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puede crear un nuevo cambio desde esta página, el cual se vinculará al material que haya seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Envíe el archivo de objeto de GLPI a otra URL de su elección o genere un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Bloqueos

Los bloqueos se utilizan para evitar que un campo sea modificado cuando se carga el inventario. Puede bloquear/desbloquear los campos que desee en un objeto de GLPI.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/locks.md" class="button secondary">Ir a Bloqueos</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Reservas

La pestaña de reservas le permite reservar equipos, ver el calendario de reservas o cancelar la posibilidad de reservar este equipo. De forma predeterminada, los equipos no se pueden reservar; primero debe autorizar esta acción manualmente.

<a href="https://help.glpi-project.org/glpi-12/tools/reservations.md" class="button secondary">Ir a Reservas</a>

***

## Dominios

Puede adjuntar dominios a su computadora. Los dominios también están vinculados a otros objetos como registros, Problema, etc.

<a href="https://help.glpi-project.org/glpi-12/management/domains.md" class="button secondary">Ir a Dominios</a>

***

## Aplicaciones

Las aplicaciones incluyen todas las aplicaciones de negocio gestionadas dentro de GLPI. Se pueden vincular a otro objeto de GLPI (computadora, aplicación, etc.) así como a otra aplicación.

<a href="https://help.glpi-project.org/glpi-12/management/appliance.md" class="button secondary">Ir a Electrodomésticos</a>

***

## Bases de datos

La lista de bases de datos muestra las bases de datos descubiertas mediante el inventario automático y aquellas ingresadas manualmente.

<a href="https://help.glpi-project.org/glpi-12/management/databases.md" class="button secondary">Ir a Bases de datos</a>

***

## Información de importación

La información de importación es aquella que se carga y se rige por las reglas de importación de equipos (**`Administration`** > **`R`ules** > **`Rules for import and link equipments`**)

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue cambiado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---