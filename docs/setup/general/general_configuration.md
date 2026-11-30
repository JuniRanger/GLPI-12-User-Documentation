[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/general_configuration.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Configuración general

Esta pestaña le permite personalizar el comportamiento principal de la aplicación.

***

## Información básica

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/IwKJCnh2sxEEZF2eFvI9/basics_informations.png" alt=""><figcaption></figcaption></figure>

* **URL de la aplicación**: se utiliza en varios enlaces proporcionados dentro de la aplicación, en notificaciones y para la API. Se define en el momento de la instalación, basándose en la URL que se utilizó.
* **Texto en el cuadro de inicio de sesión**: texto específico que se mostrará en la parte superior del bloque de inicio de sesión.
* **Enlace de ayuda para una interfaz simplificada**: enlace a la ayuda mostrado para los usuarios que utilizan la interfaz simplificada.
* **Enlace de ayuda de la interfaz estándar**: enlace a la ayuda mostrado para los usuarios que utilizan la interfaz estándar.
* **Límite predeterminado de decimales**: Número predeterminado de decimales después de la coma.
`Frequently Asked Questions <FAQ>`* Permitir acceso anónimo a las preguntas frecuentes**: permite acceder a ** sin iniciar sesión en GLPI. Se mostrará un enlace para acceder a las preguntas frecuentes debajo del área de inicio de sesión una vez activado.
* **Permitir subidas sin autenticación**: ¡Advertencia! **No utilice esta opción si su GLPI es accesible desde Internet.**. Utilícelo bajo su propio riesgo.

***

## Pantalla dinámica

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/P4marFESTO7aMNxSNigO/dynamic_display.png" alt=""><figcaption></figcaption></figure>

* **Tamaño de la página para el menú desplegable (paginación mediante desplazamiento)**Número de elementos que se muestran en una lista desplegable con cada desplazamiento.
* **No mostrar el motor de búsqueda en los menús desplegables si el número de elementos es inferior a**: la búsqueda en las listas desplegables no se mostrará si hay menos resultados de los configurados aquí.

***

## Motor de búsqueda

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Ipbb2TorbmbuxerLnjlo/search_engine.png" alt=""><figcaption></figcaption></figure>

* **Elementos observados**: permite mostrar *elemento visualizado* criterio que permite la coincidencia en las columnas mostradas (No / Sí, último criterio / Sí, criterio predeterminado).
* **Búsqueda global**: activa la búsqueda global al añadir un campo de búsqueda en la parte superior de la interfaz.
* **Todo**: comportamiento idéntico a *elementos vistos*, pero añade un *todo* criterio.
* **Límite predeterminado de los resultados de búsqueda (página)**: número máximo de resultados de búsqueda que se muestran a la vez en todas las páginas de búsqueda.
* **Límite predeterminado de caracteres (campos de texto de resumen)**: número máximo de caracteres que se muestran y son visibles en los resultados de búsqueda. Si, por ejemplo, muestra el contenido de un ticket, este se truncará a este número de caracteres.
* **Límite predeterminado de longitud de la URL**: idéntico al anterior, pero se aplica a las URL.

***

## Bloqueo de elementos

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/j8bI8sEDvDE2CtlC8UUg/item_locks.png" alt=""><figcaption></figcaption></figure>

* **Utilice los candados**: permite habilitar/deshabilitar los bloqueos. Los bloqueos limitan la modificación de un elemento cuando otro usuario ya está trabajando en el objeto en cuestión. Esto evita que dos personas modifiquen la misma información en el mismo objeto al mismo tiempo.
* **Perfil que se utilizará al bloquear elementos**: permite identificar qué perfil podrá bloquear los objetos de GLPI (solo un perfil estará autorizado para bloquear un objeto).
<details>* Lista de elementos a bloquear**Seleccione el tipo de objeto que desea bloquear (se pueden seleccionar varios).

**

<summary>Objetos con cierre</summary>

* Base de conocimiento
* Presupuestos
* Certificados
* Cambios
* Contactos
* Contratos
* Documentos
* Entidades
* Alimentación RSS
* Proveedores
* Grupos
* Impresoras
* Licencias
* Enlaces externos
* Líneas telefónicas
* Software
* Hardware de red
* Modelos de cartuchos
* Modelos de consumo
* Monitores
* Nombres de red
* Notas
* Ordenadores
* Problemas
* Perfiles
* Proyectos
* Periféricos
* Tickets
* Teléfonos
* Usuarios

</details>

***

## Proyecto - Estado de la tarea

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/PyuCJwsxanNvCP8SLU7c/project_task_state.png" alt=""><figcaption></figcaption></figure>

Selección predeterminada de los estados de las tareas al crearlas.

* **Estado de tareas no iniciadas**: Nuevo / En progreso / Cerrado
* **Estado de las tareas en curso**: Nuevo / En progreso / Cerrado
* **Estado de las tareas completadas**: Nuevo / En progreso / Cerrado

***

## Inicio de sesión automático

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/8m3raeyc9kYFG49kVFI8/auto_login.png" alt=""><figcaption></figcaption></figure>

* **Tiempo de habilitar "Recordarme"**: número de días antes de que se requiera nuevamente la contraseña para las cuentas locales (hasta 60 días).
* **Estado predeterminado del cuadro de verificación**: marcar o desmarcar *Recuerda mi información* caja en la página de inicio de sesión.
[](Menú desplegable de origen en la página de inicio de sesiónhttps://help.glpi-project.org/doc-plugins/plugin-glpi-network/oauthsso.md: mostrar o no la lista de fuentes de autenticación externas (no afecta a las autenticaciones con )OAuth SSO* ****).


---