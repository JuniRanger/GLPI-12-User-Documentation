> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/overview/actions.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Acciones

## Acciones

Las diferentes acciones disponibles en un objeto dependen de los permisos asignados en el perfil de usuario.

De igual manera, ciertas acciones en la pestaña dependen del permiso del perfil, como las acciones masivas.

Esta página describe únicamente las acciones principales que pueden aplicarse a diferentes tipos de objetos. Si una acción es específica de un objeto, se describirá en la documentación de dicho objeto.

***

## Creación <a href="#action-add" id="action-add"></a>

{% @arcade/embed url="<https://app.arcade.software/share/B5g5420tGgGiOJ20W1Tf>" flowId="B5g5420tGgGiOJ20W1Tf" %}

El permiso para crear un objeto depende del permiso definido en el perfil de usuario.

Para todos los Activos de inventario, la creación se realiza de la misma manera:

1. Inicie sesión en GLPI;
2. Vaya a la página del objeto, por ejemplo, **`Assets`** > **`Computers`** para agregar una computadora;
3. Haga clic en el botón <i class="fa-plus-large">:plus-large:</i> ubicado en el menú horizontal;
4. Si el objeto de inventario cuenta con gestión de plantillas, elija la plantilla a aplicar;
5. Llene los diferentes campos del formulario vacío;
6. Valide.

Una opción ubicada en las preferencias de usuario, *Después de la creación, ir al elemento creado*, permite elegir, tras crear un objeto, si se debe mostrar el objeto recién creado o mostrar un nuevo formulario vacío para crear otro.

***

## Modificación

{% @arcade/embed url="<https://app.arcade.software/share/rteleSYVHLwmVuRPGnih>" flowId="rteleSYVHLwmVuRPGnih" %}

El permiso para modificar un objeto depende del permiso definido en el Perfil de usuario.

Para todos los objetos de inventario, la creación se realiza de la misma manera:

1. Inicie sesión en GLPI;
2. Vaya a la página del objeto; por ejemplo, para modificar una computadora, vaya a **`Assets`** > **`Computers`**;
3. O de forma alternativa: busque el objeto en el motor de búsqueda disponible en la parte superior de la lista de objetos;
4. Se pueden presentar entonces dos opciones de modificación:

> * Modificación individual:
>
>   > 1. Haga clic en el nombre del objeto;
>   > 2. Modifique los campos;
>   > 3. Haga clic en el botón **Update**.
> * Modificación masiva:
>
>   > 1. Seleccione la casilla de verificación ubicada a la izquierda del nombre del objeto;
>   > 2. Haga clic en el botón **Actions**;
>   > 3. Elija actualizar;
>   > 4. Seleccione el campo a modificar;
>   > 5. Ingrese el nuevo valor para el campo;
>   > 6. Haga clic en el botón **Post**.

***

## Visualización

{% @arcade/embed url="<https://app.arcade.software/share/d7cl1OwlnYvuLB8WcnFI>" flowId="d7cl1OwlnYvuLB8WcnFI" %}

El permiso para mostrar un objeto depende del permiso `read` en el Perfil de usuario.

Si no se otorga el permiso para mostrar un objeto, el nombre de dicho objeto no aparecerá en los distintos menús de GLPI. Por ejemplo, si el permiso para leer un objeto de tipo `Computer` no se otorga en el perfil del usuario, el submenú `Computer` no aparecerá en el menú `Assets`, incluso si se otorga el permiso para modificar un `Computer`.

Para todos los objetos de inventario, mostrar un objeto se realiza de la misma manera:

1. Inicie sesión en GLPI;
2. Vaya a la página del objeto; por ejemplo, para mostrar una computadora, vaya a **`Assets`** > **`Computers`**;
3. O de manera alternativa: busque el objeto en el motor de búsqueda disponible en la parte superior de la lista de objetos;
4. Haga clic en el nombre del objeto.

***

## Adjuntar un documento

{% @arcade/embed url="<https://app.arcade.software/share/4ijQ5fHnGNf0Q8kLHvEl>" flowId="4ijQ5fHnGNf0Q8kLHvEl" %}

Cuando esté disponible para el tipo de elemento, adjuntar un documento se realiza de la misma manera:

1. Inicie sesión en GLPI;
2. Vaya al menú del objeto; por ejemplo, para adjuntarlo a una computadora, vaya a **`Assets`** > **`Computers`**;
3. O de manera alternativa: busque el objeto en el motor de búsqueda disponible en la parte superior de la lista de objetos;

Hay dos opciones disponibles:

* Adjunto individual:

  > 1. Haga clic en el nombre del objeto;
  > 2. Seleccione la pestaña **Documents**;
  > 3. Seleccione un documento o haga clic en el botón **Choose** para agregar un documento nuevo;
  > 4. O asocie un documento existente;
  > 5. Haga clic en el botón **Add**.
* Adjunto masivo:

  > 1. Seleccione la casilla de verificación ubicada a la izquierda del nombre del objeto;
    > 2. Haga clic en el botón **Acciones** y elija **Agregar un documento**

GLPI mostrará entonces el formulario del objeto con el documento recién adjuntado.

***

## Adjuntar un contrato

{% @arcade/embed url="<https://app.arcade.software/share/CLSErvhhBZK2J0E8OqXe>" flowId="CLSErvhhBZK2J0E8OqXe" %}

Cuando esté disponible para el tipo de elemento, adjuntar un contrato se realiza de la misma manera:

1. Inicie sesión en GLPI;
2. Vaya al menú del objeto, por ejemplo, para adjuntarlo a una computadora, vaya a **`Assets`** > **`Computers`**;
3. O alternativamente: busque el objeto en el buscador disponible en la parte superior de la lista de objetos;

Hay dos opciones disponibles:

* Adjunto individual:

  > 1. Haga clic en el nombre del objeto;
  > 2. Seleccione la pestaña **Contratos**;
  > 3. Seleccione un contrato;
    > 4. Haga clic en el botón **Agregar**.
* Adjunto masivo:

  > 1. Seleccione la casilla de verificación ubicada a la izquierda del nombre del objeto;
  > 2. Haga clic en el botón **Acciones** y elija **Agregar un contrato;**
  > 3. Seleccione el contrato y haga clic en **Agregar.**

Luego, GLPI mostrará el formulario del objeto con el contrato recién adjuntado.

***

## Transferencia entre entidades

{% @arcade/embed url="<https://app.arcade.software/share/DmZ281PDCO010MfNetdV>" flowId="DmZ281PDCO010MfNetdV" %}

Las Entidades abren la posibilidad de definir perfiles de transferencia para mover elementos entre entidades. Esto permite de manera notable la transición de un GLPI de una sola entidad a un GLPI multientidad.

Para realizar una transferencia, primero es necesario verificar que el perfil utilizado tenga los permisos para realizar transferencias (**`Administration`** > **`Profiles`** > **`Administration`** > **`Read permission on transfer`**).

Para realizar una transferencia:

1. Configure las acciones realizadas por la transferencia en Administración de reglas de negocio de transferencia;
2. Verifique que el perfil que realiza la transferencia tenga permisos sobre la entidad de origen y la entidad de destino (la solución más simple es usar un perfil recursivo desde la entidad raíz);
3. Vaya a la entidad raíz (`See all`);
4. Desde la lista de objetos, seleccione el elemento a transferir;
5. Elija **Agregar a la lista de transferencia** y luego **Validar**;
6. En el **Modo de transferencia**, seleccione un perfil de configuración de transferencia que se haya creado en el paso 2;
7. Seleccione la entidad de destino a la cual se transferirá el objeto;
8. Haga clic en **Ejecutar**;
9. Verifique en la entidad de destino que el objeto esté presente.

!!! info
    Si un elemento vinculado no existe en la entidad de destino, se creará automáticamente si el perfil de transferencia solicita conservarlo.

    Ejemplo: al transferir un `Computer` con un proveedor definido en la información contable: si este proveedor solo existe en la entidad de origen, se creará en la entidad de destino; sin embargo, un proveedor definido en la entidad raíz con la recursividad habilitada no se volverá a crear.

!!! warning
    La ubicación y el grupo deben actualizarse para la entidad de destino.

***

## Eliminación

{% @arcade/embed url="<https://app.arcade.software/share/HVdg4r3pQ0wQkL2WhCdX>" flowId="HVdg4r3pQ0wQkL2WhCdX" %}

El permiso para eliminar un objeto depende del permiso `delete` en el perfil de usuario.

Para todos los objetos de inventario, la eliminación de un objeto se realiza de la misma manera:

1. Inicie sesión en GLPI;
2. Vaya a la página del objeto; por ejemplo, para eliminar una computadora, vaya a **`Assets`** > **`Computers`**;
3. O de manera alternativa: busque el objeto en el motor de búsqueda disponible en la parte superior de la lista de objetos;
4. Luego, son posibles dos opciones de eliminación:
   * Eliminación individual:

     > 1. Haga clic en el nombre del objeto;
     > 2. Haga clic en el botón **Delete**;
   * Eliminación masiva:

     > 1. Seleccione la casilla de verificación ubicada a la izquierda del nombre del objeto;
     > 2. Haga clic en el botón **Actions**;
     > 3. Seleccione **Put on trashbin**.

En ambos casos, será necesario elegir entre:

* *Move to trash* si el objeto tiene una papelera asociada. En este caso, el objeto se puede restaurar más tarde;
* *Delete permanently* si el objeto no tiene una papelera asociada. En este caso, GLPI pedirá confirmación antes de eliminar definitivamente el objeto de la base de datos.


---