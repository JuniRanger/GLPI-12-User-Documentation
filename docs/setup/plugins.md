[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/plugins.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
{% hint style="warning" %}Plugins

Añadir y mantener extensiones (plugins) en GLPI.

{% endhint %}
Antes de instalar o actualizar un complemento, se recomienda realizar una copia de seguridad de la base de datos de GLPI.
`Setup > Plugins`

La primera vez que accedas a la página de complementos, 
# , se le preguntará si desea utilizar la interfaz de usuario del mercado o la lista de complementos más antigua. Independientemente de su elección, siempre puede cambiar entre las interfaces de usuario haciendo clic en los botones "Mercado" y "Complementos" en la parte superior de la página. Puede instalar complementos utilizando ambos métodos. Si un complemento se instala a través del mercado y manualmente por alguna razón, se utilizará la versión instalada a través del mercado.

***

## Utilizando el mercado de complementos

Para utilizar el mercado, necesitará una clave de registro de GLPI Network. Si no está pagando una suscripción a GLPI Network, aún puede obtener una clave gratuita de <https://services.glpi-network.com>. Después de obtener la clave, puede introducirla en `Setup > General` en `GLPI Network` tab.

### Encontrar complementos

En la interfaz de usuario del mercado de complementos, haga clic en el `Discovery` use la tecla Tab para ver la lista de todos los complementos disponibles a través del mercado. Estos incluyen complementos oficiales (gratuitos y de suscripción) y complementos de la comunidad. En el lado izquierdo, puede seleccionar una categoría para filtrar los complementos y utilizar la barra de búsqueda para limitar aún más los resultados.

![Discover tab in Marketplace](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/FOO8QbbOieafY4JkMzs0/marketplace_discover.png)

Cualquier complemento que tenga `GLPI NETWORK` requiere una suscripción no gratuita. Estos complementos también indicarán el nivel requerido, por ejemplo `BASIC`, ``ESTÁNDAR`or `AVANZADO``. Cada nivel de pago incluye los complementos de los niveles inferiores.
`marketplace`Instalar complementos

En el lado derecho de cada complemento, debería ver un botón para instalarlo o uno o más mensajes de error que expliquen por qué no se puede instalar. Cuando encuentre un complemento disponible para instalar, puede hacer clic en el botón de instalación para descargar automáticamente la última versión disponible para su versión de GLPI e instalarla.

Los complementos instalados a través del marketplace se almacenan en ![Search a plugin in marketplace](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/lxzeo7z0nqonmpxP4E9y/search_plugin.png) carpeta en la raíz de su instancia de GLPI.

Después de la instalación, el botón de instalación cambiará a un interruptor de activación. Deberá hacer clic en ese botón para activar el complemento después de la instalación.

!!! info


    ### 
    Algunos complementos requieren una configuración específica. Puede hacer clic en el icono de la llave inglesa para acceder a esta configuración. Este complemento también aparecerá en el módulo correspondiente (soporte, administración, herramientas, administración, configuración).

### Actualizar los complementos

En la interfaz de usuario del mercado en `Installed` En la pestaña, puede ver todos los complementos instalados actualmente.

De forma similar a la instalación de complementos, habrá un botón de actualización que indique si hay una actualización disponible o uno o más errores si hay algún problema que impida la actualización. Al igual que con la instalación de complementos, deberá volver a habilitar los complementos después de la actualización.

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/TBDAY3FgqJnePeahyFmu/update_plugin.png" alt="Update a plugin in marketplace"></div>

***

## Instalación manual

### Instalar complementos

La principal forma de descubrir nuevos complementos es a través de [catálogo de complementos](https://plugins.glpi-project.org). Cada complemento debe tener un enlace de descarga que te llevará a una página de GitHub, al sitio web de GLPI Network Services (si es un complemento de suscripción) o a alguna otra página que ofrezca las descargas.

!!! info
    Un complemento puede tener varias versiones y, normalmente, cada versión solo es compatible con ciertas versiones de GLPI, así que asegúrese de descargar la versión del complemento que sea compatible con su versión de GLPI. Si intenta instalar o actualizar un complemento que no es compatible con su versión de GLPI, esto debería indicarlo en la interfaz web de GLPI.

Después de descargar el complemento, deberá extraerlo a la `plugins` carpeta en su directorio de GLPI. La nueva carpeta dentro `plugins` debería ser el nombre "interno" del complemento. Este es un identificador en minúsculas que no contiene espacios. Dentro de esa carpeta deben haber al menos dos archivos llamados `hook.php` y `setup.php`.

Una vez que el complemento esté instalado `plugins` carpeta, se detectará automáticamente por GLPI y aparecerá en tu lista de complementos.

Todos los complementos listados tendrán un conjunto de acciones en el lado derecho (o un mensaje que indica por qué no se pueden instalar o actualizar). Después de instalar o actualizar un complemento, deberá volver a habilitarlo.

### Desinstalación de complementos

Cuando desinstales un complemento utilizando el botón de desinstalación en la lista de complementos o en la interfaz de usuario del marketplace, no elimina el código del complemento y el complemento seguirá apareciendo en la lista de complementos para volver a instalar.

Para eliminar permanentemente el complemento, es necesario eliminar la carpeta del complemento. Después de eliminar la carpeta del complemento, debería estar disponible una nueva acción "limpieza" para el complemento en GLPI. Esto eliminará la referencia al complemento de la base de datos.

<div align="left"><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/IaSdDIME7FOaqTAMidFg/uninstall_plugin.png" alt="Uninstall plugin"></div>

***

## Complementos y actualización de GLPI

Cuando se actualiza GLPI, la ejecución de los complementos se suspende. Esto le permite conservar el estado de un complemento antes de la actualización de GLPI y restaurarlo a su estado anterior una vez que la actualización se haya completado. La ejecución de los complementos se reanudará automáticamente cuando la actualización sea solo una actualización de corrección de errores (por ejemplo, de 11.0.x a 11.0.y), pero esto deberá hacerse manualmente en caso de una actualización importante o intermedia (de 11.0.x a 11.1.y o 12.0.z). Esto evita tener que activar los complementos uno por uno y evita activar un complemento que no se haya activado.

Si GLPI funciona de forma anómala, también puede utilizar esta opción para suspender todos los complementos y comprobar si el problema se debe a un complemento que haya instalado.

`Suspend execution of all plugins`Para suspender sus complementos, haga clic en ![Plugins enabled](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/60k9SJAULAIJVDMHd8WP/plugins_enabled.png):

* 

`Resume execution of all active plugins`Para reactivar el estado de los complementos antes de la suspensión, haga clic en ![Plugins suspended](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/bKnMSo3Ja2A3EokQ1GMm/plugins_suspended.png):

* 


---