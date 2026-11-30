> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/inventory.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Inventario

## Habilitar inventario

Para acceder al inventario, debe habilitarse desde **`Administration`** > **`Inventory`**

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-78ecade8eb72f8e8b865e48719364c9803b6f787%2Fenable-inventory.png?alt=media" alt=""><figcaption><p>Habilitar inventario</p></figcaption></figure>

***

## Opciones de inventario

Existen varias opciones de configuración posibles una vez que el inventario está habilitado, como importación, virtualización, etc.

<figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-4949127f37d987b95eb9d59ca3f263799158c0f0%2Finventaire-en.png?alt=media" alt=""><figcaption><p>Opciones de inventario</p></figcaption></figure>

### Autenticación de agentes

La autenticación de agentes añade una capa de seguridad al inventario. Si un agente intenta registrarse en el inventario sin un método de autenticación, GLPI lo rechazará.

Se pueden configurar 2 métodos:

* **OAuth - Credenciales de cliente**: creación de un [cliente OAuth](https://help.glpi-project.org/glpi-12/setup/oauth-clients.md) que permite la autenticación de activos.
* **Autenticación básica**: autenticación mediante un ID y contraseña.

!!! danger
    Le recomendamos encarecidamente que **utilice** uno de los **métodos de autenticación** para **proteger** sus **informes** de inventario.

<a href="https://glpi-agent.readthedocs.io/en/latest/man/glpi-agent.html#glpi-agent" class="button secondary" data-icon="shield">Ver la documentación del agente</a>

### Opciones de importación

Puede configurar la información que se reportará durante un inventario:

* Volúmenes
* Unidades de red
* Unidades extraíbles
* Software
* Monitores
* Impresoras
* Periféricos
* Antivirus
* Procesos
* Entornos
* Activos no administrados

**Estado predeterminado**: define un estado cuando se reporta un nuevo activo en el inventario

**Frecuencia de inventario (en horas):**

**Entidad predeterminada**: define la entidad en la que se reportará el hardware (entidad raíz de forma predeterminada)

**Importar un monitor con coincidencia parcial de número de serie:**

### Configuración relacionada

**Rules**: Permite agregar reglas de inventario a los Activos

**Network port type**: agrega y define [tipos de puerto de red](https://help.glpi-project.org/glpi-12/tabs/network_ports.md)

### Virtualization

* **Import virtual machines**: permite importar máquinas virtuales presentes en un equipo
* **Computer type**: define el tipo de equipo para una máquina virtual
* **Create a computer for virtual machines**: permite crear un equipo cuando se detecta una máquina virtual en un ordenador (luego será visible en el inventario como un Activo)
* **Create components for virtual machines**: GLPI intentará crear componentes a partir de la información de la MV enviada por el host. No lo use si planea inventariar las MV directamente.

### Components

Permite o no el reporte de componentes de Activos:

* Processors
* Hard drives
* Memories
* Soundcards
* Network cards
* Tarjetas de red virtuales
* Tarjetas gráficas
* Tarjetas SIM
* Unidades de disco
* Fuentes de alimentación
* Controladores
* Baterías

### Limpieza de agentes

**Actualizar los agentes que no se han comunicado con el servidor durante (en días)**: permite configurar una acción (consulte abajo) después de un tiempo definido cuando un agente no se ha comunicado con el servidor durante X días

**Acción**: limpiar agentes, cambiar el estado, enviar el activo a la papelera

***

## Importar archivos de inventario

La importación de archivos permite agregar uno o más equipos desde un archivo `JSON`, `XML` o `OCS`. También puede importar un archivo comprimido con múltiples archivos de inventario.


---