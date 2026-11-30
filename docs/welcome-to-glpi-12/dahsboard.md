[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/welcome-to-glpi-12/dahsboard.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Panel de control

Los paneles de control de GLPI permiten visualizar datos de ITSM en tiempo real para gestionar las actividades de soporte y los activos de TI.

* **Gráficos personalizables**: Dinamiza el seguimiento con una amplia variedad de formatos de visualización (gráficos circulares, gráficos de barras, gráficos de líneas, mapas de calor o simples contadores numéricos).
* **Filtros avanzados**: Dirigir con precisión los datos por período, entidad, grupo, categoría o estado del ticket para obtener indicadores personalizados.
* **Vistas adaptadas**Organice sus paneles según las necesidades, arrastrando y soltando, para crear paneles de control empresariales dedicados a técnicos, gerentes de servicio o administración.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-edeacba46f45f7db6bd16f4aa9a1f4b77cbad4ec%2Fdashboard-view.png?alt=media" alt=""><figcaption><p>Vista del panel principal</p></figcaption></figure>

Por defecto, se crean 3 paneles de control:

* **Central**Incluye algunos datos sobre los activos de TI y el soporte.
* **Activo**: Dedicado a los datos de inventario.
* **Soporte**: Dedicado al soporte de datos.

Estos paneles pueden modificarse o eliminarse según sus necesidades.

***

## Crear un panel de control

<i class="fa-plus">Haga clic en </i>:plus:*  icono junto a la lista desplegable.
`Add`Introduzca un nombre y haga clic * ****.
<i class="fa-plus">El panel de control entra inmediatamente en modo de edición. Haga clic en </i>:plus:*  icono en el área de trabajo para añadir un mosaico.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-7215e8e46e24d7abc5e88c86b29b8b8d1c0d0006%2Fdashboard-add.png?alt=media" alt=""><figcaption><p>Añadir un elemento</p></figcaption></figure>

* Seleccione el color de la baldosa utilizando los colores predefinidos o el selector de color.
* Seleccione el tipo de datos que desea mostrar. Dependiendo de los datos, se ofrecerán varios widgets. Una opción le permite limitar el número de puntos de datos.

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-522a65b62a2c6a690e12094d7fed41784e9db22f%2Fdashboard-widget.png?alt=media" alt="" width="536"><figcaption><p>Lista de widgets</p></figcaption></figure></div>
<img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-0d14ea4fb983cc3d8166afd8ebbf923a20311f28%2Farrows-double-nw-se%20(1).png?alt=media" alt="" data-size="line">El icono 
* permite ajustar el tamaño del elemento.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-7ea8a6d84b6d2aae31bff844536d24ebb0e185b8%2Fdashboard-dimension.png?alt=media" alt=""><figcaption><p>Redimensionar un widget</p></figcaption></figure>
<i class="fa-floppy-disk">Una vez que haya completado su panel de control, haga clic en el icono de guardar. </i>:disco flexible:
*  al lado del nombre de su panel.

### Opciones de los mosaicos

En el modo de edición, hay varias opciones para modificar sus mosaicos.

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-0be1161fa29f8e0e3d0e7067e526e2ef8fc5399b%2Fdashboard-tile-options.png?alt=media" alt=""><figcaption></figcaption></figure></div>

<table><thead><tr><th width="91">Icono</th><th>Acción</th></tr></thead><tbody><tr><td><i class="fa-arrows-rotate-reverse">:flechas-rotar-en-sentido-contrario:</i></td><td>Actualizar los datos</td></tr><tr><td><i class="fa-pen-to-square">:pen-to-square:</i></td><td>Editar el elemento</td></tr><tr><td><i class="fa-x">:x:</i></td><td>Cerrar las modificaciones</td></tr><tr><td><i class="fa-page">:página:</i></td><td>mostrar los datos</td></tr><tr><td><i class="fa-download">:descargar:</i></td><td>Descargar la imagen</td></tr></tbody></table>

### Opciones de widget

Si hace clic en el icono de edición, se ofrecerán varias opciones para modificar sus widgets.

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-e53651c422f97cf6ab73a2376beadac2b201450e%2Fdashboard-widget-options.png?alt=media" alt="" width="515"><figcaption><p>Opciones del widget</p></figcaption></figure></div>

* **Color de fondo** : cambiar el color del elemento del panel de control
* **Datos** : cambiar el tipo de datos
* **Widget** : cambiar el tipo del widget
* **Utilizar paleta** **o paleta de gradientes** Seleccione una paleta de la lista proporcionada o utilice una paleta generada a partir del fondo.
* **Mostrar etiquetas de valor en puntos/barras** : solo para gráficos de barras
* **Mostrar etiquetas en el gráfico** : Mostrar información en el gráfico; se utiliza, por ejemplo, para gráficos de pastel
* **Mostrar leyenda** : muestra la leyenda correspondiente a los colores del widget
* **Limitar el número de datos** Limitar la cantidad de datos que se muestran para evitar gráficos ilegibles y tiempos de carga excesivos.

***

## Barra de acciones

La barra de acciones en la parte superior derecha le permite modificar, copiar o compartir sus paneles. Esta opción está disponible si tiene los permisos correspondientes. Consulte la sección de perfil para obtener más información.

<a href="https://help.glpi-project.org/glpi-12/administration/profiles/configurationtab.md" class="button secondary" data-icon="address-card">Ver perfiles</a>

<table data-search="false"><thead><tr><th width="136" align="center">Icono</th><th>Acción</th></tr></thead><tbody><tr><td align="center"><i class="fa-arrows-rotate-reverse">:flechas-rotar-en-sentido-contrario:</i></td><td>Permite la actualización automática</td></tr><tr><td align="center"><i class="fa-moon">:luna:</i></td><td>Activa el modo oscuro para los paneles de control</td></tr><tr><td align="center"><i class="fa-copy">:copia:</i></td><td>Panel duplicado</td></tr><tr><td align="center"><i class="fa-share-nodes">:compartir_nodos:</i></td><td>Panel de control compartido</td></tr><tr><td align="center"><i class="fa-trash-can">:cubo de basura:</i></td><td>Mover el panel de control a la papelera</td></tr><tr><td align="center"><i class="fa-pen-to-square">:pen-to-square:</i></td><td>Editar panel de control</td></tr><tr><td align="center"><i class="fa-expand">:expandir:</i></td><td>Configurar el panel de control en pantalla completa</td></tr></tbody></table>

***

## Filtros

Los filtros le permiten refinar todos los gráficos en un panel sin modificar su configuración original. Esto hace posible pasar de una vista general a un análisis muy específico.

* **Filtrado por tiempo**: Ajustar los indicadores en períodos móviles (últimos 7 días, mes actual, año) o definir fechas personalizadas para analizar las tendencias.
* **Filtrado organizacional**: Aislar los datos por entidad (para entornos de múltiples empresas/sitios), por grupo de técnicos o por solicitante.
* **Criterios de filtrado de negocio**: Generar informes por categoría de ticket (incidencias, solicitudes), estado (en curso, pendiente, cerrado) o nivel de prioridad/urgencia.

Un único panel de control puede ser utilizado por todo un equipo. Un responsable de servicio, un jefe de proyecto o un técnico pueden aplicar sus propios filtros para obtener la vista exacta que necesitan.

Ejemplo:

Un director de servicios de TI podría tener un panel de control global para la sección de soporte (número de tickets en curso, número de tickets vencidos, etc.), pero también podría tener un filtro para mostrar los detalles de un departamento específico (servicios de infraestructura, soporte de nivel 1, etc.) para obtener indicadores personalizados para esos departamentos.

### Añadir un filtro

<i class="fa-pen-to-square">Seleccione el panel de control deseado de la lista desplegable.
</i> Ingrese el modo de edición utilizando el icono correspondiente * :pen-to-square:*.
`Add a filter`Haz clic * ****.
* Seleccione el filtro deseado.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-2ddc840df68637bae9253b1f1ed80a15f7bf9e12%2Fdashboard-add-filter.png?alt=media" alt=""><figcaption></figcaption></figure>

### Eliminar un filtro

* Seleccione el panel de control deseado de la lista desplegable.
<i class="fa-pen-to-square">Ingrese el modo de edición utilizando el icono correspondiente </i>:pen-to-square:* .
<i class="fa-trash-can">Haz clic en el icono de eliminar </i>:cubo de basura:* .

### Lista de filtros

[](Fecha de creación#user-content-fn-1)* [^1]
[](Última modificación#user-content-fn-1)* [^1]
* Categorías de ITIL
* Ubicaciones
* Fabricantes
* Acuerdos de nivel de servicio
* Estado del elemento
* Tipos de tickets
* Grupo / Grupo solicitante
* Grupo de técnicos / Grupo asignado
* Técnico
* Usuario asignado
* Estado del ticket
* Entidad

***

## Compartir un panel de control

El icono de compartir <i class="fa-share-nodes">:compartir_nodos:</i> disponible en la barra de acciones permite compartir de varios tipos.

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-3bbeef9f79b7fa53e9c1254bdd3064b2b4c88eb8%2Fdashboard-share.png?alt=media" alt=""><figcaption><p>Compartir un panel de control</p></figcaption></figure></div>

* **Enlace directo**: Esta opción permite que cualquier persona con el enlace (y acceso a la subred donde se encuentra el servidor de GLPI, si no está disponible desde Internet) pueda acceder al panel de control compartido.
* **Iframe**Genera un enlace para incrustar un panel de control de GLPI en otro sitio web, por ejemplo.
* **Compartir con los destinatarios**Compartir un panel de control con perfiles, entidades, usuarios o grupos.
* **Personal**: Esta opción hace que el panel de control sea visible solo para usted. Otros administradores tampoco lo verán, a menos que lo comparta explícitamente.

[^1]: Esta opción muestra un selector de fechas que le permite seleccionar previamente los últimos 7 días, los últimos 30 días, etc., o seleccionar una fecha personalizada.