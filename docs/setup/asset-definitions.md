> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URLs de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/asset-definitions.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Definiciones de activos

Desde GLPI 11, el complemento de activos genéricos se ha integrado en GLPI de forma nativa. Esto permite crear tipos de activos personalizados para adaptarse a sus necesidades.

## Migración de objetos genéricos a definiciones de activos

!!! warning
    La migración de activos genéricos debe realizarse desde la base de datos de GLPI 10. No es posible importar sus activos desde GLPI 10 a GLPI 11 o 12.

Al migrar su instancia de GLPI 10 a GLPI 12, el complemento **objetos genéricos** **debe estar instalado**. Una vez completada la migración, ingrese el comando en modo CLI[^1] desde su carpeta de GLPI:

```php
php bin/console migration:genericobject_plugin_to_core
```

{% hint style="success" icon="lightbulb-on" %}
Para migraciones de GLPI 11 a GLPI 12, puede realizar una migración estándar.
{% endhint %}

***

## Definiciones

Las definiciones de activos se pueden utilizar para agregar activos que no están disponibles de forma nativa. Por ejemplo, puede agregar servidores o portátiles por separado del tipo nativo Equipos. Cada activo personalizado se puede configurar para que se comporte como cualquier otro activo mediante capacidades.

***

## Crear un activo

* Para agregar un nuevo activo, haga clic en **+ Agregar;**
* Complete la información del nuevo activo;

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/I1EPq6vJpJMWaYgZjdkK/create_asset.png" alt=""><figcaption><p>Agregar un nuevo activo genérico</p></figcaption></figure>

* Etiqueta (este campo aparecerá en la lista de activos);
* Nombre del sistema (no se puede cambiar más tarde);
* Comentarios;
* Activo;
* Icono.

!!! info
    El campo **nombre de sistema** corresponde a lo que se utilizará cuando intervenga el desarrollo. Ejemplos: llamadas a API, webhooks, etc. Puede personalizarse, pero algunas palabras están reservadas, como las clases de GLPI, por ejemplo Computer, Monitor, etc. Los elementos vinculados al nombre de sistema “Example” tendrán la clase “GlpiCustomAssetExampleAsset”

Después de la creación, aparece un mensaje de error: Actualmente no hay ningún perfil con acceso a elementos con la definición actual Debe ir a perfiles

***

## Capacidades

Las capacidades le permiten agregar comportamientos, como la capacidad de vincular software, puertos de red, contactos, etc. al activo. Cada activo puede seleccionarse y personalizarse según sea necesario.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/zlAmibYr0G0ikfSkn23H/capacities.png" alt=""><figcaption><p>Agregar nuevas capacidades al activo</p></figcaption></figure>

Lista de los comportamientos/elementos que pueden vincularse:

* Antivirus;
* Aplicaciones;
* Certificados;
* Componentes;
* Conexiones;
* Contratos;
* Instancias de bases de datos;
* Documentos;
* Dominios;
* Información financiera y administrativa;
* Búsqueda global;
* Histórico;
* Análisis de impacto;
* Inventario;
* Base de conocimiento;
* Enlaces manuales / Enlaces externos;
* Puertos de red;
* Notas;
* Sistemas operativos;
* Conectores;
* Proyectos;
* Racks;
* Gestión remota;
* Reservas;
* Zócalos;
* Software;
* Virtualización;
* Volúmenes.

#### Inventario

La capacidad **`Inventory`** permite al agente GLPI informar datos de inventario para el activo personalizado. Al habilitarla, seleccione el tipo que mejor represente al activo:

* `Generic`: activo tipo computadora (inventariado por el agente instalado en la máquina);
* `Network device`: activo inventariado por descubrimiento de red o inventario de red (SNMP), como un NAS, un controlador o una tarjeta de gestión remota;
* `Printer`: activo de tipo impresora.

Esta elección determina:

* el motor de inventario utilizado para procesar los datos recibidos;
* los **`Rules for import and link equipments`** creados automáticamente para el activo personalizado, copiados de los del tipo nativo correspondiente (Computadora, Dispositivo de red o Impresora).

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FeuiIyMQPtNlI8lJYTElF%2Finventorycapacity_bordure_en.png?alt=media&amp;token=7ecad0f1-09b9-49dd-af6a-a7d05138c8d4" alt=""><figcaption></figcaption></figure>

!!! warning
    Si el tipo no coincide con los dispositivos inventariados, estos no se adjuntan al activo personalizado, incluso con una regla **`Rules to define inventoried itemtype`** que asigne este tipo. No se escribe ningún error en los registros.

!!! info
    Cambiar el tipo elimina y vuelve a crear las reglas de importación y vinculación específicas del activo personalizado. Los cambios manuales realizados en estas reglas se pierden entonces.

!!! tip
    **Por ejemplo**

    Para mover dispositivos NAS inventariados como **`Network device`** a un activo personalizado *`Storage`*:

    1. En la pestaña **`Setup`** > **`Asset definitions`** > *`Storage`* > **`Capacities`**, habilite **`Inventory`** y seleccione `Network device`;
    2. En **`Administration`** > **`Rules`** > **`Rules to define inventoried itemtype`**, cree una regla cuya acción **`Assign itemtype`** esté establecida en *`Storage`*;
    3. Ejecute el inventario de los dispositivos nuevamente.

***

## Campos

La pestaña Campos se utiliza para agregar campos adicionales y ocultar o reordenar los nativos. Puede personalizarlos indicando si deben ser texto, URL, fecha, etc.

### Crear un campo personalizado

* Para agregar un nuevo campo, haga clic en **+ Nuevo campo**;
* Complete los campos obligatorios;

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-3c0ebc848917f58a62dfd2345b50a3e980938565%2Ffields%20(1).png?alt=media" alt=""><figcaption><p>Agregar campo personalizado</p></figcaption></figure>

* **Etiqueta**: nombre que se mostrará en el formulario del activo, resultados de búsqueda, etc.;
* **Nombre del sistema**: el campo de nombre del sistema corresponde a lo que se utilizará cuando esté involucrado el desarrollo. Ejemplos: llamadas a API, webhooks, etc. En la API heredada, el nombre del campo tiene el prefijo `custom_`; para evitar conflictos con campos estándar;
* **Tipo**: cadena, fecha, URL, desplegable, sí/no, texto, fecha y hora, número. No se puede modificar una vez guardado;
* **Ancho completo**: indica que el campo se extenderá a lo largo de todo el formulario;
* **Obligatorio**: hacerlo obligatorio o no completar el campo antes de guardar el activo;
* **Solo lectura para estos perfiles**: seleccionar uno o más perfiles con acceso de solo lectura a este campo. Los permisos más restrictivos prevalecen (consulte [perfiles](#profiles));
* **Oculto para estos perfiles**: seleccionar uno o más perfiles cuyos campos serán ocultados. Las autorizaciones en la pestaña de perfiles tienen prioridad sobre este campo. Por lo tanto, será visible para un perfil incluso si está seleccionado en este campo;
* **Valores predeterminados**: especificar un valor predeterminado.

!!! info
    Para la lista desplegable, debe seleccionar el tipo de elemento en la lista. Puede especificar si se permiten selecciones múltiples. También puede seleccionar un valor predeterminado si es necesario.

    <img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-ee069175d2b0efeb58481f4130b2e883b7ad1d1c%2Fdropdown_field%20(1).png?alt=media" alt="" data-size="original">

<details>

<summary>Detalles de la lista desplegable</summary>

* Equipos
* Monitores
* Dispositivos de red
* Periféricos
* Teléfonos
* Impresoras
*Licencias
*Certificados
*Activos no gestionados
*Aparatos
*Software
*Modelos de cartucho
*Modelos de consumible
*Líneas
*Dispositivos pasivos
*PDU
*Tickets
*Cambios
*Problemas
*Tickets recurrentes
*Presupuestos
*Proveedores
*Contactos
*Contratos
*Documentos
*Proyectos
*Certificados
*Aparatos
*Bases de datos
* Recordatorios
* Fuente RSS
* Usuarios
* Grupos
* Entidades
* Perfiles
* Ubicaciones
* Estados de los elementos
* Fabricantes
* Listas negras
* Contenido de correo en lista negra
* Filtros predeterminados
* Categoría ITIL
* Categorías de tareas
* Plantillas de tareas
* Tipos de solución
* Plantillas de soluciones
* Plantillas de aprobación
* Orígenes de la solicitud
* Plantillas de seguimiento
* Estados de proyecto
* Tipos de proyecto
* Tipos de tareas de proyecto
* Plantillas de tareas de proyecto
* Plantillas de eventos externos
* Categorías de eventos
* Motivo de pendiente
* Categorías del catálogo de servicios
* Pasos de aprobación
* Tipos de computadora
* Tipos de red
* Tipos de impresora
* Tipos de monitor
* Tipos de dispositivos
* Tipos de teléfono
* Tipos de licencia
* Tipos de cartucho
* Tipos de consumible
* Tipos de contrato
* Tipos de contacto
* Tipos genéricos
* Tipos de sensor
* Tipos de memoria
* Tipos de terceros
* Tipos de interfaz (Disco duro…)
* Tipos de gabinete
* Tipos de cargador de teléfono
* Sistemas de archivos
* Tipos de certificado
* Tipos de presupuesto
* Tipos de Simacard
* Tipos de línea
* Tipos de rack
* Tipos de PDU
* Tipos de dispositivo pasivo
* Tipos de clúster
* Tipo de instancia de base de datos
* Modelos de computadora
* Modelos de red
* Modelos de impresora
* Modelos de monitor
* Modelos de periférico
* Modelos de teléfono
* Modelos de cámara de dispositivo
* Modelos de carcasa de dispositivo
* Modelos de control de dispositivo
* Modelos de unidad de dispositivo
* Modelos genéricos de dispositivo
* Modelos de tarjeta gráfica de dispositivo
* Modelos de disco duro de dispositivo
* Modelos de memoria de dispositivo
* Modelos de placa base
*  Otros modelos de componentes
* Modelos de fuente de alimentación de dispositivo
* Modelos de procesador de dispositivo
* Modelos de tarjeta de sonido de dispositivo
* Modelos de sensor de dispositivo
* Modelos de rack
* Modelos de gabinete
* Modelos de PDU
* Modelos de dispositivo pasivo
* Sistemas de virtualización
* Modelos de virtualización
* Estados de la máquina virtual
* Encabezado del documento
* Tipos de documento
* Criticidades del negocio
* Categorías de instancia de base de datos
* Categorías de la base de conocimiento
* Calendarios
* Horarios de cierre
* Sistemas operativos
* Versiones de los sistemas operativos
* Paquetes de servicio
* Arquitecturas de los sistemas operativos
* Ediciones
* Núcleos
* Versiones de núcleos
* Fuentes de actualización
* Interfaces de red
* Redes
* Tipos de puertos de red
* VLANs
* Operadores de línea
* Tipos de dominio
* Relaciones de dominio
* Tipos de registros
* Tipos de fibra
* Tipos de cables
* Hilos de cable
* Modelos de zócalo
* Redes IP
* Dominios de Internet
* Redes Wifi
* Nombres de redes
* Categorías de software
* Títulos de usuarios
* Categorías de usuarios
* Criterios LDAP
* Valores ignorados para la unicidad
* Almacenamiento de campos del inicio de sesión en la solicitud HTTP
* Conectores
* Tipos de dispositivo
* Entornos de dispositivo
* Resoluciones
* Formatos de imagen
* Proveedores USB
* Proveedores PCI
* Categorías de webhook

</details>

### Eliminar un campo personalizado

!!! warning
    Es **imposible** **eliminar** un campo **creado por defecto**. Solo los campos agregados por el usuario pueden eliminarse. Sin embargo, es posible ocultar cualquier campo.

* Para eliminar un campo personalizado, haga clic en el icono de ocultar;

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/UbdJYpRqcGC6OxksZ1Wz/hide_field.png" alt=""><figcaption><p>Eliminar un campo personalizado</p></figcaption></figure></div>

* Luego, haga clic en el icono de la papelera. **Tenga en cuenta que esta acción es irreversible**

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lr9SSs84Cx645gE54RA0/delete_field.png" alt=""><figcaption><p>Eliminar el campo</p></figcaption></figure></div>

### Ocultar o mostrar un campo

Cada campo puede ocultarse en el formulario del activo.

* Para ocultar un campo, haga clic en el icono de ocultar;

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/UbdJYpRqcGC6OxksZ1Wz/hide_field.png" alt=""><figcaption><p>Ocultar un campo</p></figcaption></figure></div>

* Para restaurar un campo ocultado, arrastre y suelte este campo en la lista.

### Modificar un campo

Puede cambiar todos los campos, pero cierta información no se puede cambiar en un campo predeterminado.

En un campo predeterminado, puede modificar:

* **Ancho completo**
* **Obligatorio**
* **Solo lectura para estos perfiles**
* **Oculto para estos perfiles**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/FyG73LwoVVCaVerjkbqW/modify_default_field.png" alt=""><figcaption><p>Actualizar un campo</p></figcaption></figure>

En un campo personalizado, puedes modificar:

* **Etiqueta**
* **Nombre del sistema** (se modificará automáticamente al cambiar la etiqueta)
* **Ancho completo**
* **Obligatorio**
* **Solo lectura para estos perfiles**
* **Oculto para estos perfiles**
* **Valor predeterminado**
<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Yc4AG3xL8flyAhFGkVzX/modify_custom_field.png" alt=""><figcaption><p>Opción de campo</p></figcaption></figure>
!!! warning
    El **tipo** del campo **no se puede modificar** una vez que se ha guardado

### Cambiar el orden

Para cambiar el orden de la lista de campos, arrastre y suelte su campo en la posición deseada.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/paojTHVfSSv3QXObsVMs/change_order.gif" alt=""><figcaption><p>Mover un campo</p></figcaption></figure>

***

## Perfiles

La pestaña de perfiles se utiliza para autorizar ciertos permisos en los activos de este tipo

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/E2YUVUy7Zk3upntJRNFO/profiles.png" alt=""><figcaption><p>Configurar autorización de activos</p></figcaption></figure>

Puede definir los siguientes permisos para cada perfil:

* Crear
* Ver todo
* Actualizar todo
* Purgar
* Eliminar
* Ver asignados
* Ver propios
* Actualizar asignado
* Actualizar responsable

Puede agregar **perfiles** que pueden asociar Servidor con tickets, problemas o cambios. Esta pestaña permite selección múltiple

***

## Traducciones

Puede traducir la **etiqueta** y el **nombre del sistema**

* Haga clic en **+ Nueva traducción**;
* Seleccione el campo a **traducir**;
* Seleccione el **idioma**;
* Indique las traducciones deseadas;
* Haga clic en **+ Agregar**.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-6ddf06b61ace97d4f309bd007b882351ad13b96e%2Ftranslate%20(2).png?alt=media" alt=""><figcaption></figcaption></figure>

1. Agregar una nueva traducción
2. Seleccionar el campo a traducir
3. Seleccionar el idioma
4. Complete los campos de traducción:

> * Uno - la forma singular de la etiqueta
> * Muchos - la forma plural de la etiqueta
> * Otro - la traducción que aparecerá en la lista de activos

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *All*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

<br>

[^1]: Interfaz de línea de comandos