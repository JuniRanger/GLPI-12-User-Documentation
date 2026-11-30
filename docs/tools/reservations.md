[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tools/reservations.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
{% hint style="info" %}Reservas

GLPI incluye una herramienta para la reserva de equipos que permite seleccionar activos para reservarlos durante un período de tiempo. Para reservas repetitivas, es posible declarar una reserva como recurrente.

`Reservation`
Por defecto, un equipo no es reservable.

Hacer que un equipo sea reservable se realiza desde el <img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-3f095188f9c0663619aa2845069400c68ec30c9c%2Freservation-authorize.png?alt=media" alt="" data-size="original"> pestaña del formulario del equipo.


# 
{% endhint %}

![Characteristics of a reservation](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-055e391d483aa90a52515a63035b7c4a8e0ba0bc%2Freservation-view.png?alt=media)

***

## Añadir una reserva

* Para realizar una reserva, puede:
  * Vaya al objeto que se va a reservar (dependiendo de los permisos del perfil)
`Tools`Ir a `Reservations`  * ** > ****** (dependiendo de los permisos del perfil)
* Haga clic en la fecha deseada para mostrar la casilla de reserva.
  * Si accediste al elemento de GLPI a través de la pestaña "Reserva", el equipo ya estará definido (selecciona el mes, la semana, el día o el período semanal y haz clic en la fecha deseada para reservarlo).
`Tools`Si ya has ido a `Reservations``View calendar for all items`  *  > ****** > ****** tab, deberá seleccionar el elemento deseado.

![Add a reservation](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-33239e26b1f635e3f0ea5ec45552a26f21c7a208%2Freservation-add.png?alt=media)

* También puede seleccionar el elemento y utilizar la acción "Reservar".

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-9f721a6be0d36cace51efab54bdc89a506935342%2Freservation-add-2.png?alt=media" alt=""><figcaption><p>Reserva a través de la amplia acción</p></figcaption></figure>

* Seleccionar **usuario** si no ya seleccionado
* Seleccione **fecha de inicio**
* Seleccione la duración (puede especificar una fecha de finalización si la reserva excede 1 día)
* Añadir un comentario si es necesario

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-ce9402003b5af931e2ade7ac1e89aabc04407333%2Freservation-booking.png?alt=media" alt=""><figcaption><p>confirmar una reserva</p></figcaption></figure>

### Añadir una repetición

Si su reserva debe repetirse o realizarse en varios **días/semanas/meses**, puede agregar una repetición a ello

#### Repetición diaria

* Seleccionar **diario** de forma repetitiva
* seleccionar **fecha de finalización** (la reserva también se añadirá al último día seleccionado)

#### Repetición semanal

* Seleccionar **semanal** de forma repetitiva
* seleccionar **fecha de finalización** (la reserva también se añadirá al último día seleccionado)
* Seleccione los días en que tendrá lugar la prueba.

#### Repetición mensual

* Seleccionar **mensual** de forma repetitiva
* seleccionar **fecha de finalización** (la reserva también se añadirá al último día seleccionado)

En la lista desplegable, seleccione:

> * Cada mes, en la misma fecha
> * Cada mes, en el mismo día de la semana (por ejemplo, si su reserva es el martes del 2 de cada mes, la repetición tendrá lugar en el mismo día del mes siguiente).

![Global reservation planning](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-5fad155d6a4fe1975d18aca6a96c19b4d8be83db%2Freservation-global-view.png?alt=media)**

## Ver una reserva

El equipo reservado se mostrará en la planificación de reservas global.

*

También puede ver el horario específico para un elemento reservable haciendo clic en el <i class="fa-calendar-day">:calendario:</i> icono. También se puede crear una reserva a partir de este calendario.

![Specific reservation planning](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-c5141b8963152ba26a03f982a92e44612ed31b61%2Freservation-global-item.png?alt=media)

Puede ver todas las reservas haciendo clic en "Ver calendario para todos los artículos".`Tools``Reservations`** > ******)

***

## Encontrar un artículo gratuito

`Tools`Para simplificar su búsqueda de equipos, puede ir a `Reservations``Find a free item in a specific period`*  > ****** > ******

![Find a free item with no result](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-d5201282b36590ff72b37d7491ecfcbcd335a0c1%2Freservation-free-period.png?alt=media)

![Find a free item with results](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-ebed1625e529b0d2b1ae632ae413b88e9a3cb615%2Freservation-free-period-advanced.png?alt=media) Si no obtiene resultados, puede ampliar su búsqueda a todos los tipos de objetos de GLPI sin tener en cuenta todas las ubicaciones.

*

* Para continuar con la reserva, haga clic en el calendario de reservas y siga los pasos anteriores.

![Delete a reservation](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-e009105f6bcf9d2d1d24eabe535a942fb8a3ad9f%2Freservation-delete.png?alt=media)**

## Eliminar o modificar una reserva

Puede modificar una reserva haciendo clic en ella. Si modifica una instancia, solo se modifica la seleccionada. Si desea modificar toda la serie, deberá eliminarla y comenzar de nuevo, o modificarlas una por una.

Para eliminar una reserva, haga clic en ella y haga clic en "eliminar permanentemente". Si desea eliminar todas las instancias, puede hacer clic en "eliminar todas" y luego "eliminar permanentemente".

*

***

## Desactivar la reserva

* Desde el objeto de GLPI, puede desactivar la reserva o eliminar la opción de reserva.
* Haga clic en una de las 2 opciones disponibles:

1. **Hacer inaccesible** : desactiva la función de reserva, y también se desactivan las reservas. Si el objeto vuelve a ser reservable, las reservas existentes volverán a estar visibles.
![Delete a reservation](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-df9e746aaf7f3b1c6ee325e935e34090e2315fdb%2Freservation-disale.png?alt=media)2. Prohibir reservas** Desactiva y elimina todas las reservas actuales. El equipo ya no puede reservarse.

**

![Administration tab](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-b279efc0b1501e6cdbd68696a06e75b42811d87c%2Freservation-administration-en.png?alt=media)**

## Pestaña de administración

Esta pestaña muestra todos los elementos disponibles para reservar. En cuanto a los elementos principales de GLPI, ofrece un motor de búsqueda con acciones masivas.

*

* Si hace clic en el nombre del artículo, volverá a la hoja de equipos.
* Si hace clic en el icono de la programación, será redirigido a la programación del equipo.
* También puede agregar un comentario haciendo clic en "None" o en el comentario existente, si lo hay.