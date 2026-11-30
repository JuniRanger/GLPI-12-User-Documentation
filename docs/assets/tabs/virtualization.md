> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/tabs/virtualization.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Virtualización

Esta pestaña muestra los sistemas de virtualización (máquinas virtuales, contenedores, jaulas...) asociados a un host.

![module assets - virtualization](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/w8phUA2BlerDx2IifCyW/virtualization.png)

!!! tip
    Puede volver a montar la máquina virtual en la pestaña de activos o incluirla en la pestaña de virtualización del host que las aloja. Para realizar este cambio, vaya a **Administración** > **Inventario** > **Virtualización**.

    <img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/PGzWIbytG3DdURB4vYOE/virtualization-import-type.png" alt="module assets - import type for virtualization" data-size="original">

La información disponible varía de un sistema a otro: para una máquina virtual, por ejemplo, incluye:

* Nombre
* Inventario automático
* Sistema de virtualización
* Modelo de virtualización
* Estado
* UUID
* Número de procesadores
* Memoria asignada
* Así como el nombre de la máquina física (el host).

GLPI establece el enlace entre un host y una máquina virtual basándose en el identificador único (UUID). En algunos casos, es posible que el UUID sea diferente dentro de la máquina física y de la máquina virtual; por lo tanto, es imposible realizar el enlace automáticamente.

Se admiten varios sistemas, incluidos HyperV, VMWare, VirtualBox, WSL, etc.

La única forma de vincular manualmente una máquina virtual a una máquina física es asignar el *mismo* UUID a la máquina virtual declarada en el host y a la máquina virtual dentro de GLPI.

!!! info
    Si se utiliza el inventario nativo o una herramienta de inventario de terceros, la información de virtualización se puede importar y actualizar automáticamente.

## Agregar una máquina virtual

* Para agregar una nueva máquina virtual, haga clic en **Agregar una máquina virtual**
* Ingrese la información de la nueva máquina

![module assets - add a new virtual machine](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Uqd7kJYQYlujuiC4749F/virtualization-add.png)

* Al hacer clic en **+**, puede agregar un nuevo elemento para:
  * Sistema de virtualización
  * Modelo de virtualización

Puede administrar estos elementos en **Configuración** > **Listas desplegables** > **Máquinas virtuales**

![module assets - manager your VM](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/KlOTp3pcoqdYTKaMM7Re/virtualization-manage.png)

!!! info
    Una máquina agregada manualmente se identificará de forma predeterminada como inventario automático: No. Esta información no se puede modificar.

## Eliminar una máquina virtual

* Para eliminar una máquina virtual, debe hacer clic en esto (en los activos directamente o en la pestaña de virtualización del host).
* Haga clic en **Enviar a la papelera**
* Si la máquina virtual era un equipo en los activos, haga clic en la papelera.
* Seleccione la **casilla de verificación**
* Haga clic en **Acciones**
* Eliminar permanentemente (mantenga o elimine los dispositivos según sea necesario).

![module assets - manager your VM](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/PynbqpBD1hCVhxJ8hiLb/virtualization-delete.png)

!!! info
    Si la máquina virtual sigue presente en el host, se volverá a montar durante el próximo inventario. Por lo tanto, también deberá eliminarla del host.


---