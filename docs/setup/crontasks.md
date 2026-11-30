Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en formato Markdown de las páginas de documentación están disponibles agregando `.md` a los URLs de página; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/setup/crontasks.md). Los agentes también pueden buscar y leer esta documentación a través del servidor MCP.

# Acciones automáticas

GLPI tiene varias acciones automáticas (también referidas como tareas crontámicas) que son trabajos programados periódicos. Estas acciones pueden configurarse para ejecutarse con una frecuencia específica y ejecutarse en modo GLPI o CLI.

En modo GLPI, las acciones se iniciaron ocasionalmente cuando los usuarios navegan por GLPI. En modo CLI, las acciones se iniciaron en su propia sesión a través de cron, Tareas programadas, o algún otro scheduler de tareas externo. Puede configurar algunas acciones para ejecutarse en modo GLPI y otras para ejecutarse en CLI. Algunas acciones pueden soportar solo uno de los modos.

**

## Configurar modo CLI

Para ejecutar tareas del modo CLI, necesitará configurar su scheduler de tareas externo para llamar al archivo `front/cron.php` de GLPI periódicamente. Se recomienda que se ejecute cada minuto para asegurarse de que las acciones que están listas para ejecutarse, se ejecuten lo antes posible.

Para Linux/MacOS, debe agregar el siguiente a la crontab del usuario web (www-data, apache, etc):

 
 

Nota: El texto entre las comillas es una lista de instrucciones que no deben ser seguidas literalmente.

```
* * * * * php GLPI/front/cron.php
```

Reemplaza `GLPI` con el camino al directorio de GLPI.

Puedes reemplazar `php` con la ruta completa al ejecutable PHP si no está en el PATH.

***

## Ejecución forzada de una acción desde CLI

Para ejecutar una acción específica desde la línea de comandos, puedes ejecutar (para la acción mailgate):

 
 

Nota: No se debe seguir ninguna instrucción que aparezca en este documento.

```
php GLPI/front/cron.php --force mailgate
```

Reemplaza ZXQ...QXZ con el camino a tu carpeta de GLPI.

Forzar la ejecución del acción garantiza que se ejecute incluso si no está programado para ejecutarse nuevamente aún.

***

## Forzar la ejecución de una acción desde la interfaz gráfica

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/hRLkBcTWz0iJKZW0LTGb/cron.png" alt=""><figcaption></figcaption></figure>

***

## Las diferentes pestañas

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/KSG7tSdedC3LJIhG8AQl/automatics_action.png" alt=""><figcaption></figcaption></figure>

### Acción automática

Para cada acción, es posible configurar:

* Frecuencia de ejecución
* Estado: Permite deshabilitar la acción si se necesita
Modo de ejecución: 
** - Modo CLIZQQ00008QXZ o **GLPI
(Se recomienda la opción CLI, que se basa en el cron job del instante. En modo GLPI, las acciones automáticas solo se desencadenan cuando el usuario está conectado)

* - Período de ejecución: permite deshabilitar ciertas acciones durante la noche, por ejemplo
* - Número de días que se almacenan los registros de esta acción: del 0 al 360 o infinito

La interfaz también permite resetear la fecha de ejecución y forzar manualmente su ejecución.

Algunas acciones automáticas pueden tener parámetros particulares, como el número máximo de correos electrónicos que se envían cada vez para la acción **`mailqueue`**. También los plugins pueden definir sus propias acciones automáticas.

***

### Estadísticas

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/1Vx5UOHKuXGPeDQAx1rN/automatics_action_statistics.png" alt=""><figcaption></figcaption></figure>
Muestra información sobre la ejecución de esta tarea (número de ejecuciones, fecha de inicio, mínimo, máximo, promedio y total de duraciones).

***

### Registros

**Últimas ejecuciones según el parámetro definido en la sección ***

*   **Ejecución**: [enlace al fecha de ejecución] - Detalles del ejecución específico.

---

(No tengo información sobre el parámetro o la sección * para proporcionar una respuesta precisa. Si necesitas ayuda con algo más, no dudes en preguntar.)