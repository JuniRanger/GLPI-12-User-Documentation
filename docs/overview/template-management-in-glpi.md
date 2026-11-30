> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/overview/template-management-in-glpi.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Gestión de plantillas en GLPI

## Introducción

Para ciertos tipos de objetos en GLPI, es posible crear nuevos objetos (computadoras, por ejemplo) utilizando plantillas predefinidas. Una plantilla define un modelo de creación donde ciertos campos son fijos o se calculan mediante una función. Por ejemplo, en el caso de una computadora, una función podría calcular el número de inventario.

La gestión de plantillas es accesible a través del botón *Plantillas* ubicado en la barra de menú.

***

## Activos

Para los Activos, la plantilla define un objeto estándar predeterminado donde ciertos campos están precargados y se pueden reutilizar más tarde para crear nuevos objetos. Esto simplifica significativamente la adición de una gran cantidad de objetos que son casi idénticos.

Como ejemplo, para preparar el inventario de 20 impresoras idénticas donde solo difieren el número de serie y el número de inventario:

* Primero, se crearía una plantilla correspondiente a este modelo de impresora.
* En esta plantilla se rellenan todos los campos que no van a cambiar (fabricante, modelo, etc.).
* Las 20 impresoras se crearán entonces a partir de esta plantilla.

Al crear una nueva impresora a partir de esta plantilla, el número de serie y el número de inventario son los únicos campos a ingresar; los demás campos ya están definidos.

Puede crear una plantilla de forma retroactiva a partir de un Activo utilizando la acción "Crear una plantilla" del menú "Acciones" en el formulario de un Activo.

### Incremento

Se proporciona un mecanismo de llenado automático e incremento para ciertos campos que pueden ser identificados por el . Estos campos (nombre, número de inventario, etc.) se completan automáticamente cuando se crea el objeto. Para utilizar este mecanismo, el campo correspondiente en la plantilla debe contener una cadena que siga la sintaxis descrita a continuación.

La cadena en el campo:

* debe comenzar con el carácter `<` y terminar con el carácter `>`.
* puede contener los siguientes caracteres especiales que se reemplazan automáticamente:

  > * `\g` busca el número en todos los campos idénticos según el mismo formato;
    > * `#`: se reemplaza por un contador con tantos dígitos como caracteres `#` consecutivos haya;
  > * `\Y`: se reemplaza por el año de 4 dígitos;
  > * `\y`: se reemplaza por el año de 2 dígitos;
  > * `\m`: se reemplaza por el mes;
  > * `\d`: se reemplaza por el día.

Por ejemplo, al crear una impresora, es posible utilizar este mecanismo en la plantilla de la impresora para generar automáticamente números de inventario.

Supongamos que queremos un número de inventario en el formato: `YEAR+MONTH+DAY+fixed code structure equal to 555 + fixed operation code equal to 1234 + 2-DIGIT COUNTER`; entonces el campo de número de inventario en la plantilla será: `<\Y-\m-\d-555-1234-##\>`.

Con cada creación de impresora, la primera impresora tendrá como número de inventario `1984-JAN-02-555-1234-01`, la segunda impresora `1984-JAN-02-555-1234-02`, y así sucesivamente.

***

## Plantillas de Ticket

Al igual que con los objetos de inventario, hay plantillas disponibles para los tickets. Una plantilla de ticket le permite personalizar la interfaz de creación de tickets según el tipo y la categoría del ticket.

Los comportamientos que se pueden modificar son:

* La lista de campos obligatorios para la creación del ticket;
* La lista de campos cuyo valor está predefinido;
* La lista de campos que estarán ocultos.

!!! info
    Para el control de campos obligatorios, solo se verificarán los campos disponibles en la interfaz de usuario. Por lo tanto, si un campo se configura como obligatorio pero no es visible en la interfaz, no activará un error. Al definir campos obligatorios, se muestran las interfaces en las que se utilizan dichos campos.

Una plantilla se adjunta a la entidad donde fue creada y puede ser visible en las subentidades.

Las plantillas predeterminadas se pueden definir a nivel de entidad o a nivel de perfil. Para los perfiles, solo se pueden adjuntar plantillas de la entidad raíz que sean visibles desde las subentidades.

Las plantillas predeterminadas también se pueden definir por categoría de ticket.

Al crear un ticket, la plantilla utilizada es, en orden de prioridad:

1. Primero, la plantilla definida en la categoría y tipo seleccionados.
2. Luego, la plantilla predeterminada para el perfil actual del usuario.
3. Por último, la plantilla predeterminada para la entidad de creación del ticket.

!!! warning
    En los últimos dos casos, si la plantilla define un nuevo par de tipo/categoría, entonces se vuelve a probar el primer caso con estos nuevos valores.

!!! info

    * Al actualizar un ticket, se aplica el mismo orden de prioridad para determinar los campos obligatorios.
    * Si se modifica alguno de los parámetros de entidad, perfil, tipo o categoría mientras se completa el ticket, la plantilla que se utilizará se buscará nuevamente de acuerdo con estos nuevos valores.
    * La plantilla se utiliza para crear [tickets recurrentes](broken://pages/204fa67c2b73329887eaef04628f7ee8861c806f#recurrent-tickets).


---