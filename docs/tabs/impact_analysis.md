[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tabs/impact_analysis.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
{% hint style="info" %}Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura, que muestre las dependencias y los impactos en caso de pérdida de equipos. Esto se puede guardar y exportar.

<img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-0d528514dcd34eae59e65a915976882527bf7cf7%2Fanalysis_impact-1%20(1).png?alt=media" alt="module assets - example analysis impact" data-size="original">
Tomaremos un ejemplo sencillo. Un router está conectado a un switch, al cual está conectado una torre que contiene un servidor.

{% endhint %}

# 

## Conceptos

Es necesario comprender dos conceptos:

* **Impacto**: representado por defecto por una flecha roja. Si este elemento encuentra un problema, esto afectará a todos los elementos relacionados.
{% hint style="info" %}* Dependencia**: representado por defecto por una flecha azul. Una dependencia es un elemento que se verá directamente afectado por el impacto. Una dependencia no necesariamente afecta a los elementos a los que está relacionada.

**
Un elemento importante a comprender es que debe situarse en el contexto del elemento en cuestión. Si selecciona un interruptor, los impactos y las dependencias serán diferentes si selecciona un elemento relacionado con el interruptor.
{% endhint %}

***

## Crear un análisis de impacto

Su equipo debe estar encendido antes de poder utilizar el análisis de impacto.

Si volvemos a nuestro ejemplo anterior, comenzaremos con el primer elemento, es decir, el router.

`Assets`Ir a `Network devices`*  > ****
* Seleccione el hardware de red que necesite
* En **análisis de impacto** tab, el dispositivo en el que se encuentra mostrará
* En la barra de la derecha, haga clic en **+**
* La lista de categorías aparece, elige la que mejor se adapte a tus necesidades (aquí, hardware de red para conectar nuestro switch a nuestro router).
![module assets - creation](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FKTOgvYjcgc4qeRqukAza%2Fanalysis_impact-2.png?alt=media\&token=f0cfbd74-fff0-4c50-b17f-f067d0131d1b)Arrastra y suelta el hardware que desees.
*  Haz lo mismo con todo el hardware que desees.

Obtendrás un resultado similar (dependiendo de cómo hayas colocado tus elementos).

*

***

## Agregar enlaces

Ahora que nuestros materiales han sido ubicados, necesitamos agregar los enlaces para verificar su impacto y sus dependencias (o ambos).

* Desde el menú de la derecha, haga clic en el **línea diagonal** icono
* Su ratón aparecerá entonces con un **+**
* Mantenga el cursor sobre el primer elemento y suelte el cursor sobre el elemento al que desea enlazar.
![module assets - add connection](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-0d528514dcd34eae59e65a915976882527bf7cf7%2Fanalysis_impact-1%20\(1\)Repita la operación para todos los elementos deseados.

* .png?alt=media)

***

![module assets - explain connection](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FospH1jMv4kDHBO4LPVMF%2Fanalysis_impact-3.png?alt=media\&token=fd28ebe9-1385-44fd-9855-7e7b19348891)Explicación de los enlaces

Como se mencionó anteriormente, es necesario comprender el contexto del elemento seleccionado. Lo que vemos en el diagrama anterior es que todos los enlaces están en rojo. Esto significa que, si el router fallara, todos los siguientes elementos se verían afectados.

Si nos situamos en ## Estante 1**, el comportamiento no será el mismo:

**

En este ejemplo, **desde el punto de vista de la unidad Rack 1**, el único componente de hardware que podría afectar la infraestructura si fallara es **SRV-GLPI**. **Estante 1** depende de **Router EDGE-51** y **Interruptor A3**. Están en azul (dependencia) porque no se verían afectados si el Rack 1 experimentara un problema.

![module assets - dependency/imapct](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/60ipMqpcHiumRdc1MZ38/analysis_impact-4.png)**

## Dependencia e impacto en el mismo hardware

Podemos agregar un router a nuestro ejemplo, que estará conectado al primer router original:

*

* Para hacer esto, cree una relación en una dirección y luego en la otra utilizando **línea diagonal** Opción vista arriba.

Las flechas moradas indican que están interdependientes y que ambas se verían afectadas si una de ellas experimentara un problema. Por lo tanto, ambas son dependientes y se ven afectadas.

![module assets - No impact](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fe7XGrjqOJAcIyJ2D7Qdj%2Fanalysis_impact-5.png?alt=media\&token=7ab5ae29-8a41-4e24-8588-c23c9df487d0)**

## Sin impacto

Existe un tipo de enlace adicional, aquellos que no tienen dependencia ni impacto:

*

Las flechas negras indican que, desde el elemento en el que se encuentra, no habrá ningún impacto si ese elemento falla. En nuestro ejemplo, estamos en **Estante 1**. Esto no se comunica con **Estante 2**, por lo que no habrá dependencia ni impacto en caso de fallo.

![](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FvouAQhwzGzchpj5K6Lq1%2Faugmented-reality.svg?alt=media\&token=9d392b86-05f3-4ef3-b705-1a15ada7fb50)**

## Grupos

Los grupos se pueden crear utilizando *icono en el menú de la derecha.

Los grupos le permiten ver todos los elementos que dependen de otro equipo. Puede crear un nombre para el grupo y elegir un color de fondo.

![module assets - Groups](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-90831465a2d9c44abc25fa129a2bb92881eb2960%2Fanalysis_impact-6%20\(1\)(1).png?alt=media)

Para eliminar un grupo, haz clic derecho sobre él y selecciona "eliminar". Esto solo elimina el grupo, no los elementos que contiene.

***

## Guarda tu análisis de impacto

Recuerde guardar su proyecto con el <i class="fa-floppy-disk">:disco flexible:</i> icono

***

<i class="fa-trash-can">Eliminar elementos

Puede eliminar un elemento utilizando </i>:cubo de basura:##  icono. Esto elimina el elemento y el enlace.

***

## Descarga tu proyecto

Puede descargar su análisis de impacto utilizando <i class="fa-download">:descargar:</i> icono. El formato de descarga es PNG.

***

<i class="fa-expand">Amplíe su análisis

Utilice </i>:expandir:##  ícono para que tu análisis se muestre en pantalla completa.

También puedes utilizar la rueda del ratón para acercar y alejar.

***

## Configuración de enlaces

Puede configurar ciertas opciones utilizando <i class="fa-sliders-up">:sliders-up:</i> ícono:

<div align="left"><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2F2qJ0raQpQ02CJeHX1OXZ%2Fanalysis_impact-7.png?alt=media&amp;token=0ff255d0-bd68-41a0-9212-80f7ccf0a5ff" alt="module assets - Groups"></div>

***

## Visibilidad

En la visibilidad, puede elegir mostrar solo los impactos y/o las dependencias.

***

## Colores

En la pestaña "Colores", puede cambiar los colores de las dependencias, los impactos y los impactos de las dependencias.

***

## Profundidad máxima

La profundidad máxima es el número de elementos que se pueden mostrar en su análisis de impacto. Si selecciona "infinito", no habrá límite de visualización.