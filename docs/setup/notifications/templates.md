[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/notifications/templates.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Plantillas de notificación

Una plantilla es un objeto global de GLPI que define la información que se incluye en una notificación y el formato de esa información.

La creación de una plantilla es una operación compleja, que afecta a los usuarios. Por lo tanto, las plantillas solo pueden ser modificadas por Administradores con *Actualizar* permiso para *Configuración* De acuerdo. Además, una plantilla no está vinculada a una entidad, lo que significa que no es posible delegar su gestión a un administrador de una subentidad.

Una plantilla refleja una comunicación con un usuario y puede estar disponible en varios idiomas gracias a un mecanismo de traducción. El uso de etiquetas (es decir, marcadores que son independientes del idioma utilizado) permite crear una traducción genérica, disponible para todos los idiomas de GLPI.

GLPI viene con un conjunto de plantillas predefinidas para todas las notificaciones (tickets, reservas, información financiera, cartuchos, consumibles, licencias, sincronización de MySQL...).

## Parámetros

### Plantilla de notificación

Primera pestaña.

* **Nombre**: Nombre del modelo
* **Tipo**: Tipo de objeto de GLPI al que se aplica la plantilla
* **Comentarios**: (opcional) Información adicional
{% hint style="info" %}* CSS**: (opcional) Hoja de estilo utilizada para el modelo en HTML

**
Los plantillas son globales; no están definidas a nivel de entidad, como las notificaciones.
{% endhint %}

### Traducción del modelo

Pestaña que enumera las diferentes notificaciones definidas por idioma y permite agregar un nuevo idioma.

* **Idioma**: Indica el idioma al que se refiere esta traducción. Si no se selecciona ningún idioma en la lista desplegable, esta traducción será la predeterminada para esta plantilla.
* **Asunto**Asunto del correo electrónico.
* **Cuerpo del texto de correo electrónico**Texto plano sin formato, utilizado en casos en los que no se permite el uso de HTML. Si el campo está vacío, se genera a partir del texto del cuerpo HTML.
{% hint style="info" %}* Cuerpo del correo electrónico en formato HTML**: Texto con diseño HTML.

**
Una traducción predeterminada es aplicable a todos los idiomas de GLPI que no tienen su propia traducción.
{% endhint %}

### Etiquetas

Las etiquetas permiten mostrar los datos del objeto que desencadena la notificación. **e.g.**: en un ticket, se pueden obtener el título, la descripción y los actores...

Una etiqueta se identifica por **##** al principio y al final.

Existen varios tipos de etiquetas:

`##<object>.<field>##`* Simple**: ** para el valor del campo de un objeto de GLPI
`##lang.<object>.<field>##`* Etiqueta**: ** para la etiqueta traducida del campo del objeto
* **Condición**: para comprobar si un campo tiene:

`##IF<object>.<field>##``##ENDIF<object>.<field>##` un valor:   >  ... *
<V>`##IF<object>.<field>=<V>##` un valor =`##ENDIF<object>.<field>##`:   >  ... *
* **Bucle**: para mostrar subobjetos:

<objects>`##FOREACH<objects>##` todo`##ENDFOREACH<objects>##`:   >  ... *
<N><objects> primero`##FOREACH FIRST <N> <objects>##` \`##ENDFOREACH<objects>##`:   >  ... *
<N><objects> último`##FOREACH LAST <N> <objects>##` \`##ENDFOREACH<objects>##`:   >  ... *


---