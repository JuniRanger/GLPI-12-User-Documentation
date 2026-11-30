> Para consultar el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles añadiendo `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/entities.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Entidades

![Global view GLPI Entities](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/5oLllSDhwSajopwG4iVe/entity_view.png)

Las Entidades son un **concepto clave en GLPI**. Tienen muchas similitudes con una jerarquía o una división dentro de una empresa y permiten aislar conjuntos organizados de manera jerárquica en una sola instancia de GLPI. El término elegido es voluntariamente neutral para adaptarse a muchos sistemas de información.

Una sola instancia (o instalación) de GLPI, cuando se compone de varias entidades, permite consolidar datos y reglas comunes. El uso de entidades permite crear un aislamiento estricto entre las unidades organizacionales.

!!! tip
    Cuando este aislamiento no es deseado, es mejor utilizar las funcionalidades ofrecidas por los *Grupos* de GLPI.

La segmentación en entidades puede tener varios objetivos:

* aislar los activos de cada división para limitar la visibilidad de los activos a grupos o usuarios
* aislar los activos de los clientes
* reproducir la jerarquía existente del directorio (LDAP, Active Directory...).

El uso de entidades es muy útil para una empresa donde la gestión es jerárquica y donde los empleados deben tener acceso a los activos según la división a la que pertenezcan.

Una vez que se crea una entidad en GLPI, el inventario de activos, los usuarios, los perfiles y el servicio de asistencia dependen de las entidades: una computadora se puede asignar a una entidad, se puede declarar un ticket en una entidad, los perfiles y las autorizaciones pueden ser específicos de las entidades... La asignación automática de entidades para usuarios y activos es posible gracias a la [gestión de reglas](broken://pages/1t9ENWF5ktLXnbDv6Y7g).

!!! info
    **Ejemplo: entidades dentro de una empresa**

![view GLPI Entities](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/oVEglNaO4HyHjzKkHOtw/glpi_entity.png)

La entidad raíz tiene dos subsidiarias (Entidad 1 y Entidad 2) que a su vez tienen dos divisiones cada una (Entidad hija 1 y 2). Cada entidad tiene acceso a sus activos y a las entidades subsidiarias:

> * **Entidad raíz** tiene acceso a sus activos, así como a todos los activos de todas las entidades
> * **Entidad 1** tiene acceso a sus activos, así como a los activos de la entidad hija 1 y 2
> * **Entidad hija 1** solo tiene acceso a sus propios activos

Un usuario puede tener diferentes autorizaciones en distintas entidades y estas autorizaciones se pueden hacer recursivas para aplicarse opcionalmente a las entidades hijas.

Por ejemplo, un usuario puede estar asociado a varias entidades con diferentes permisos en cada entidad, conservándose (o no) estos permisos en las entidades hijas. Sin permisos, solo podrán ver los elementos de su propia entidad que deseen vincular a este ticket (FAQ, activo, categoría, etc.).

Por otro lado, si un usuario tiene los permisos suficientes (ver el perfil, y proporcionaré un enlace a esa parte de la documentación), entonces podría ver ciertos elementos que no están permitidos para otros perfiles. Por ejemplo, un usuario con un perfil de técnico podría ver el inventario de su entidad, mientras que un gerente podría ver el inventario de la entidad padre y de todas las entidades hijas. También podemos suponer que un técnico de TI solo podría ver las computadoras de su entidad, mientras que un técnico de infraestructura podría ver todos los activos (equipos de red, racks, gabinetes, etc.) en esa misma entidad.

Por defecto, GLPI tiene una única entidad genérica llamada *Entidad raíz*. Esta entidad se puede renombrar a conveniencia del usuario.

Los procesos pueden variar según la entidad; por esta razón, las entidades pueden tener una administración delegada (autorización *Entidades* en el perfil). Esta delegación debe otorgarse a un número muy limitado de usuarios que estarán a cargo de la gestión completa de la entidad.

Cuando se utiliza GLPI en modo multi-entidades, la gestión de algunos parámetros de configuración puede aplicarse de manera diferente en cada entidad.

***

## Entidades

Esta pestaña enumera las subentidades existentes y permite agregar una subentidad a la entidad actual.

***

## Dirección

![view address entities](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/qJixmosecMLtGLT6VmC4/view_address_entity.png)

Esta pestaña agrupa la información administrativa de la entidad actual:

* Teléfono
* Número administrativo
* Fax
* Sitio web
* Correo electrónico
* Código postal
* Dirección
* Ciudad
* Estado/Provincia
* País
* Ubicación en el mapa
* Longitud
* Latitud
* Altitud

***

## Información avanzada

Esta pestaña agrupa los datos de identificación técnica de la entidad, aquellos relacionados con las reglas genéricas de asignación de la entidad y los relacionados con la interfaz de búsqueda de usuarios. Estos datos serán utilizados por las reglas para la asignación automática a la entidad (hardware si está vinculado con una herramienta de inventario, usuario o grupo si está conectado a un directorio LDAP, ticket si está habilitada la creación de tickets mediante el recolector de correo), así como para la importación y sincronización de usuarios provenientes de un directorio LDAP.

![Advanced informations entity](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/oqdMkQbZnAJkJeolO3yj/advanced_information_entity.png)

### Valores para las reglas genéricas de asignación a entidades

Hay tres opciones disponibles para las reglas genéricas de asignación de entidades:

* Información en la herramienta de inventario (TAG) que representa a la entidad: proveniente de la herramienta de inventario
* Atributo de información del directorio LDAP que representa a la entidad: por ejemplo, el `DN` de la entidad
* El dominio de correo electrónico reemplaza a la entidad: el dominio de correo electrónico asociado con la entidad

### Valores utilizados en la interfaz para buscar usuarios desde un directorio LDAP

Para ofrecer a un administrador de entidad la posibilidad de importar usuarios desde un directorio LDAP,

* Directorio LDAP: directorio asociado con la entidad
* Filtro LDAP asociado a la Entidad (si es necesario): filtro de búsqueda asociado con la Entidad

Este filtro de búsqueda solo tiene sentido si la definición de la Entidad se realiza agregando una restricción en el filtro LDAP. También es posible definir el dominio de correo electrónico específico de la Entidad que se puede utilizar para asignar usuarios a esta Entidad.

***

## Notificaciones

La configuración de notificaciones se realiza a nivel de Entidad.

![notifications entitu](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/rxjGeriTA1qAIUD0f3SK/notifications_entity.png)

### Opciones de notificación

* Dirección de correo electrónico del administrador
* Nombre del administrador
* Dirección de correo electrónico del remitente del correo
* Nombre del remitente del correo
* Dirección de no respuesta (No-reply)
* Nombre de no respuesta (No-reply)
* Dirección de respuesta (Reply-to)
* Nombre de respuesta (Reply-to)
* Prefijo para las notificaciones
* Retraso para enviar notificaciones por correo electrónico (herencia de la Entidad superior o retraso en minutos)
* Habilitar notificaciones por defecto (No/Sí/Herencia de la Entidad superior)
* Firma de correo electrónico
* URL de la aplicación

!!! info
    Para cada Entidad, se puede definir el retraso aplicado antes de enviar una notificación. Este retraso permite, por ejemplo, en caso de modificaciones múltiples y rápidas de un Ticket, enviar un solo correo electrónico de notificación. El seguimiento por correo electrónico de un actor también se puede definir como Sí o No.

### Opciones de alarmas

!!! info
    Si no se desea refinar la notificación a nivel de Entidad, estos parámetros se pueden definir una sola vez a nivel de la Entidad raíz; por lo tanto, cada Entidad obtendrá por defecto los valores definidos a nivel de la Entidad superior.

!!! warning
    Cada opción de alerta está asociada con una acción automática. Si la acción está deshabilitada por el administrador de GLPI, no se enviará ninguna notificación.

#### Cartridges

* **Reminders frequency for alarms on consumables**: Herencia de la entidad padre/Nunca/Cada día/Cada semana/Cada mes
* **Default threshold for cartridges count**: Herencia de la entidad padre/nunca/de 0 a 100

#### Consumables

* **Reminders frequency for alamrs on consumables**: Herencia de la entidad padre/Nunca/Cada día/Cada semana/Cada mes
* **Default threshold for consumables count**: Herencia de la entidad padre/nunca/de 0 a 100

#### Contacts

* **Alarms on contacts**: No/Sí/Herencia de la entidad padre
* **Default value**: Herencia de la entidad padre/Fin/Aviso/Fin+aviso/Fin de periodo/Fin de periodo + aviso
* **Enviar alarmas de contacto antes de**: No / Herencia de la Entidad padre / de 1 a 365 días

#### Información financiera y administrativa

* **Alarmas sobre información financiera y administrativa**: No / Sí / Herencia de la Entidad padre
* **Valor predeterminado**: Herencia de la Entidad padre / Fecha de vencimiento de la garantía
* **Enviar alarmas de información financiera y administrativa antes de**: No / Herencia de la Entidad padre / de 1 a 365 días

#### Licencias

* **Alarmas sobre licencias vencidas**: No / Sí / Herencia de la Entidad padre
* **Enviar alarmas de licencia antes de**: No / Herencia de la Entidad padre / de 1 a 365 días

#### Certificados

* **Alarmas sobre certificados vencidos**: No / Sí / Herencia de la Entidad padre
* **Enviar alarmas de certificados antes**: No / Herencia de la entidad padre / de 1 a 365 días
* **Frecuencia de recordatorios para alarmas de certificados**: Herencia de la entidad padre / Nunca / Cada día / Cada semana / Cada mes

#### Reservations

* **Alertas sobre reservaciones**: No / Herencia de la entidad padre / de 1 a 365 horas

#### Tickets

* **Alertas sobre tickets que no se han resuelto desde**: No / Herencia de la entidad padre / de 1 a 365 días

#### Tickets / Changes <a href="#tickets-changes" id="tickets-changes"></a>

* **Frecuencia de recordatorios de aprobación**: Herencia de la entidad padre / Nunca / Cada día / Cada semana / Cada mes

#### Domains

* **Alarmas sobre vencimientos de dominios**: No / Sí / Herencia de la entidad padre
* **Cercanía de vencimiento de dominios**: No / Herencia de la entidad principal / de 1 a 365 días
* **Dominios vencidos**: No / Herencia de la entidad principal / de 1 a 365 días

***

## Asistencia

Esta pestaña es visible si se otorga la autorización *Leer o modificar parámetros de entidad* en el perfil. La pestaña agrupa los parámetros de entidad aplicables a los ticket:

### Configuración de plantillas

* **Plantilla de ticket**: la plantilla seleccionada se usará para la creación de cada ticket;
* **Plantilla de cambio**: la plantilla seleccionada se usará para la creación de cada ticket;
* **Plantilla de problema**: la plantilla seleccionada se usará para la creación de cada ticket;

### Configuración de ticket

* **Calendario**: calendario predeterminado de la entidad para calcular el tiempo de resolución de los ticket y el cambio de fecha objetivo; este calendario estará preseleccionado al crear un SLA;
* **Tipo de ticket predeterminado**: tipo predefinido para la creación de ticket; útil para la creación de ticket mediante el recolector de correo electrónico;
* **Asignación automática de ticket, cambios y problemas**: permite asignar automáticamente un ticket;
  * *No*
  * *basado en el activo y luego en la categoría*: si el ticket tiene un activo asociado y este activo tiene un administrador técnico o grupo, se asignará a este técnico y/o grupo; de lo contrario, si el ticket tiene una categoría definida, se asignará al administrador técnico o grupo de la categoría
  * *basado en la categoría y luego en el activo*: si el ticket tiene una categoría definida y esta categoría tiene un administrador técnico o grupo, se asignará a este administrador técnico o grupo; de lo contrario, si el ticket tiene un activo asociado, se asignará a este técnico y/o grupo del activo
* **Marcar como privado el seguimiento añadido por un proveedor a través de un recolector de correo electrónico**: No/Sí/Heredar de la entidad superior
* **Anonimizar agentes de soporte**:
    * *Heredidad de la Entidad padre*
  * *Deshabilitado*
  * *Reemplazar el nombre del agente y del grupo con un nombre genérico*
  * *Reemplazar el agente y el grupo con un apodo personalizable*
  * *Reemplazar el nombre del agente con un nombre genérico*
  * *Reemplazar el nombre del agente con un nombre personalizable*
  * *Reemplazar el nombre del grupo con un nombre genérico*
* **Mostrar iniciales para usuarios sin foto**: No/Sí/Heredidad de la Entidad padre
* **Contrato predeterminado**: Herencia de la entidad padre / Contacto en la entidad Ticket

!!! tip
    Cuando selecciona la opción de anonimización para usar un nombre personalizado, aparecerá un nuevo campo de apodo en el perfil del grupo y/o del usuario (si se encuentra en la entidad en la que seleccionó esta opción). Por lo tanto, este nombre personalizado será visible para los usuarios.

### Configuración del cierre automático

!!! tip
    Si el mensaje `Purge ticket action is disabled` está presente, vaya a Configuración > Acciones automáticas y active la acción `purgeticket`.

* **Cierre automático del ticket resuelto después de**: permite realizar un cierre llamado "administrativo"; si el cierre se establece en *inmediatamente*, el ticket se cerrará tan pronto como se resuelva, lo que bloqueará la aprobación de la solución por parte del solicitante. Este cierre lo realiza una acción automática que, por lo tanto, debe estar activa. Desde nunca hasta 365 días
* **Purga automática de los tickets cerrados después de**: permite cerrar los tickets una vez que se han resuelto después de un cierto período de tiempo. Desde nunca hasta 365 días

### Configuración de la encuesta de satisfacción: Tickets

* **Configuración de la encuesta de satisfacción**: Externa o interna (si es externa, aparecerá un campo de URL para indicar la URL de la encuesta)
* **Crear encuesta después de**: Enviar un correo electrónico después de que el ticket haya sido resuelto (lo antes posible hasta 90 días)
* **Tasa para activar la encuesta**: Desactivado hasta el 100%
* **Duración de la encuesta**: Duración de tiempo que la encuesta estará activa (sin especificar hasta 100 días)
* **Tasa máxima**: Puntuación máxima permitida (1 a 10)
* **Tasa predeterminada**: Número predeterminado ingresado al recibir la encuesta
* **Comentario obligatorio si la puntuación es <= a**: 1 a 10
* **Para tickets cerrados después de**: Indique una fecha para comenzar a enviar encuestas

!!! tip
    La encuesta puede ser interna (formulario de satisfacción de GLPI) o delegada a una herramienta de terceros. Para cada Entidad, se puede definir la fecha de la encuesta (retraso después del cierre del ticket) así como la tasa de encuesta a generar. Para evitar que se tengan en cuenta los tickets antiguos al activar la encuesta, un campo *Para tickets cerrados después de* contiene la fecha de activación para saber qué tickets deben tenerse en cuenta. De hecho, si las encuestas se reactivan después de un tiempo de desactivación, este campo debe configurarse para excluir los tickets antiguos. Para encuestas externas, la URL de la encuesta se puede generar automáticamente utilizando las etiquetas definidas a continuación.

**Lista de etiquetas disponibles para la URL de la encuesta:**

| ETIQUETA                | Nombre                                                      |
| ----------------------- | --------------------------------------------------------- |
| `[TICKET_ID]`           | ID del ticket                                               |
| `[TICKET_NAME]`         | Nombre del ticket                                         |
| `[TICKET_CREATEDATE]`   | Fecha de creación del ticket                              |
| `[TICKET_SOLVEDATE]`    | Fecha de resolución del Ticket                                    |
| `[TICKET_PRIORITY]`     | ID de prioridad del Ticket                                        |
| `[TICKET_PRIORITYNAME]` | Nombre de prioridad del Ticket                                      |
| `[ITILCATEGORY]`        | ID de categoría ITIL                                          |
| `[ITILCATEGORY_NAME]`   | Nombre de categoría ITIL                                        |
| `[SOLUTIONTYPE_ID]`     | Id de tipo de solución                                          |
| `[SOLUTIONTYPE_NAME]`   | Nombre de la solución                                       |
| `[REQUESTTYPE_ID]`      | ID de origen de solicitud                                   |
| `[REQUESTTYPE_NAME]`    | Nombre de origen de solicitud (teléfono, mesa de ayuda...) |
| `[TICKETTYPE_ID]`       | Tipo de Ticket                                              |
| `[TICKETTYPE_NAME]`     | Nombre del tipo de ticket (gestión de incidentes o solicitud de servicio) |
| `[SLA_TTO_ID]`          | ID de TTO (Time To Own - Tiempo para Apropiación)         |
| `[SLA_TTO_NAME]`        | Nombre de TTO (Time To Own - Tiempo para asignar)                                    |
| `[SLA_TTR_ID]`          | ID de TTR (Time To Resolve - Tiempo para resolver)                                  |
| `[SLA_TTR_NAME]`        | Nombre de TTR (Time To Resolve - Tiempo para resolver)                                |
| `[SLALEVEL_ID]`         | ID de nivel de SLA                                              |
| `[SLALEVEL_NAME]`       | Nombre del nivel de SLA                                         |

!!! info
    Otra pestaña también le permite ver las encuestas de satisfacción para los cambios, incluyendo las mismas opciones que para los tickets.

### Mesa de ayuda

* **Mostrar propiedades de los tickets en la mesa de ayuda**: Esta opción permite mostrar o no la información vinculada a los tickets visible por los perfiles de autoservicio (urgente, categoría, asignación, etc.)

***

## Activos

Esta pestaña permite configurar las diferentes fechas presentes en la información administrativa y financiera y algunas otras opciones de activos a nivel de Entidad.

![global view of asset's entity](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/7xIg5Tixbvq9BN0dN6GD/assets_view.png)

### Autocompletar fechas para información financiera y administrativa

* **Fecha de compra**
* **Fecha de pedido**
* **Fecha de entrega**
* **Fecha de puesta en marcha**
* **Fecha de inicio de garantía**
* **Fecha de baja**

Las posibles acciones automáticas son:

* Completar cuando el elemento adquiere un estado particular;
* Completar copiando otra fecha (garantía, entrega, etc.);
* Sin llenado automático

### Software

La opción *Entidad para la creación de software* permite redirigir la creación de software a otra Entidad en un nivel superior de la jerarquía. Esta funcionalidad se aplica a *todo* el software de la Entidad; si la redirección debe definirse solo para algún software, se debe utilizar el [diccionario de software](https://help.glpi-project.org/glpi-12/administration/dictionnaries.md).

### Transferencia

*

**Modelo para la transferencia automática de Entidades en inventarios**

: GLPI también permite transferir una computadora a otra Entidad si se modifica uno de los criterios utilizados para la asignación a una Entidad. Si la opción Modelo para la transferencia automática de computadoras a otra Entidad indica un modelo existente, cada vez que se actualice una computadora desde la herramienta de inventario, se volverá a ejecutar el motor de reglas de negocio de asignación de Entidades. Si la Entidad resultante es diferente de la Entidad actual, la computadora se transferirá a la nueva Entidad.

**Posible opción** :

* *Completa*
* *Sin transferencia automática*

!!! info
    Esta opción de configuración no está presente si solo tiene una Entidad en su instancia.

### Inventario automático

Este campo se usa si tiene varios servidores GLPI. Cuando se establece este campo, el agente podrá recuperar la configuración de las tareas de implementación, recopilación e inventario ESX desde el servidor especificado. Esto evita redirecciones del servidor web si no desea utilizarlas.

### Actualización automática de los elementos relacionados con las computadoras

Este campo le permite especificar si la información sobre los equipos (impresoras, periféricos, etc.) conectados a las PC se puede actualizar o no cuando un usuario inicia sesión o en la próxima actualización del inventario. También puede elegir el comportamiento cuando el equipo se desconecta.

La información que se puede administrar

* Nombre de usuario alternativo
* Usuario
* Grupo
* Ubicación
* Estado

Puede **copiar** o **no ** **al conectar o actualizar el campo correspondiente** Puede **eliminar** o **no ** al **desconectar**

***

## Personalización de la interfaz de usuario

Esta pestaña le permite configurar reglas CSS personalizadas por cada Entidad, especificar si se heredan los CSS personalizados de una Entidad superior o deshabilitar por completo los CSS personalizados.

![custom your CSS entity](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/q1BSR9ddm68oJqV8PNtg/custom_css.png)

<a href="https://help.glpi-project.org/glpi-12/advanced-configuration/custom_palettes.md" class="button secondary">Ver Creación de paletas</a>

***

## Seguridad

Esta pestaña le permite forzar o no la autenticación de dos factores (2FA). Puede consultar el [artículo dedicado](https://github.com/glpi-network/gitbook/blob/develop/first-steps/preferences.md#two-factor-authentication-tab) para obtener más información

![View securiry tab](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/9Fl1EjVaNrU8M0CFi3pn/security_tab.png)

***

## Inicio de Helpdesk

Esta pestaña le permite personalizar la página de inicio (la página de inicio del perfil de autoservicio) y la información que contiene.

![Helpdesk home tab](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WGeGS5eQNS27JbE3blXj/helpdesk_home.png)

Desde el mosaico **+ Agregar mosaico**, puede agregar 3 tipos de mosaicos:

* **Página de GLPI**: por ejemplo, catálogo de servicios, PFAQ, etc.
* **Página externa**
* **Formulario**: le permite seleccionar un formulario existente

Para la página de GLPI y la página externa, puede elegir:

* *Un título*
* *Una descripción*
* *Una ilustración* (existente o agrega una nueva)

Para los formularios, se pueden crear desde **`Administration`** *> **`Forms`***, consulta el artículo dedicado para obtener más información

<a href="https://help.glpi-project.org/glpi-12/administration/forms.md" class="button secondary">Ir a Formularios</a>

### Ilustraciones personalizadas

Puedes personalizar la visualización de la página de inicio del portal de autoservicio utilizando ilustraciones. Puedes modificar las ilustraciones a la derecha y a la izquierda.

### General

* **Título principal**: Muestra un mensaje personalizado en la página de inicio
* **Barra de búsqueda**: Habilitar o deshabilitar la barra de búsqueda debajo del mensaje de bienvenida
* **Catálogo de servicios**: Habilitar o deshabilitar el catálogo de servicios
* **Expandir categorías en el catálogo de servicios**: Expandir las categorías del catálogo de servicios si el catálogo está habilitado
* **Orden de clasificación predeterminado para el catálogo de servicios**: Alfabético / Alfabético inverso / Popular

### Translation

Estos elementos se pueden traducir al idioma deseado para que coincidan con el idioma seleccionado por el usuario.

Estas traducciones están disponibles en **`Setup`** > **`General`** > **`Helpdesk`**.

<a href="https://help.glpi-project.org/glpi-12/setup/general/helpdesk-translation.md" class="button secondary" data-icon="language">Ir a las traducciones del Helpdesk</a>

***

## Usuarios

Esta pestaña permite agregar un usuario a la entidad actual y asignarle un perfil, ya sea recursivo o no. La pestaña también enumera, ordenados por perfil, los usuarios de la entidad.

1. Para agregar un usuario a la entidad, seleccione el perfil en la lista desplegable
2. Seleccione el usuario
3. Especifique la recursividad
4. Haga clic en **`+ Add`**

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-75b6033db54697e5d623acbd88946761404f0909%2Fadd-user-entity.png?alt=media" alt=""><figcaption></figcaption></figure>

***

## Reglas

Esta pestaña permite crear reglas

![Rules tab](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-f0b1a1bae45f2dfe061f6babc66531a958e540be%2Frules%20\(1\).png?alt=media)

* **Asignación automática de usuarios**
* **Asignación de un elemento a una entidad**

* **Asignación de un ticket creado a través de un receptor de correo**; si la regla debe basarse en criterios, se debe abrir la regla recién creada para definir dichos criterios. Las reglas que ya son aplicables a la entidad actual también se muestran.

<a href="https://help.glpi-project.org/glpi-12/administration/rules.md" class="button secondary">Ir a Reglas</a>

***

## Documentos

La pestaña de documentos permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor anterior y el nuevo (Por ejemplo, con el campo de ubicación: Cambio de Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---