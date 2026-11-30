> Para obtener el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en formato Markdown de las páginas de documentación están disponibles agregando `.md` a los URLs de página; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/dropdowns/calendar.md). Los agentes también pueden buscar y leer esta documentación a través del servidor MCP.

# Calendario

Los calendarios utilizados en GLPI son configurables por entidad. Están caracterizados por períodos de apertura así como períodos de cierre.

Estos calendarios se utilizan en el `SLA` (véase Configurar SLAs) y la [configuración de entidades](https://help.glpi-project.org/glpi-12/administration/entities.md).

## Calendario

### Rangos de tiempo

Corresponde a los intervalos de apertura del entidad. Se pueden agregar tantos como sea necesario por día siempre y cuando estos no se superpongan.

### Tiempos de cierre

Lista los períodos de cierre asignados a este calendario y permite agregar un nuevo uno; véase [configuración de períodos de cierre de lca](#conf-close-periods).

## Todas las Informaciones

Para un artículo, todas las informaciones se muestran en una página desde la pestaña *All*. Esto muestra todos los tableros del formulario de objeto en una vista, uno debajo del otro.

## Tiempos de cierre <a href="#conf-close-periods" id="conf-close-periods"></a>

La lista de períodos de cierre es una lista plana de valores válidos. Puede ser delegada por entidad.

Un período de cierre consiste en un nombre, un período y si este período es recurrente o no.

Con respecto al campo Recurrente, si está en Yes significa que el período indicado es válido todo el tiempo. En este caso GLPI no se preocuparía del año indicado.

Es muy útil para indicar las vacaciones recurrentes cada año (Navidad, Victoria de 1945, 1 de mayo) o el período de cierre de la empresa (cerrada todos los años desde 1 hasta 31 de agosto) y especialmente evita reingresar los mismos fechas cada año.