[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/assets.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Activos

Esta pestaña le permite configurar la configuración global para el inventario de activos.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Jf0r4ZgglP22CWtDL9ks/general_config_asset.png" alt=""><figcaption><p>Configuración básica de activos</p></figcaption></figure>

## Configuración básica

* **Habilitar la información financiera y administrativa de forma predeterminada**: aplicable a todos los objetos de inventario
* **Categoría de software eliminada según las reglas del diccionario**: Es posible cambiar automáticamente la categoría de los software eliminados según las reglas del diccionario. Por defecto, se mueven automáticamente a la categoría FUSION.
* **Fin del año fiscal**: Utilizado en la sección de Gestión
* **Campos automáticos (marcados con\*)**: Al crear una plantilla, es posible agregar campos generados automáticamente a partir de una plantilla. Por ejemplo, el nombre del activo o el número de inventario. Los valores de estos campos se pueden incrementar ya sea por entidad o de forma global.
<details>* Dispositivos mostrados en el menú**: permite agregar componentes al menú de Activos:

**

<summary>Lista de componentes disponibles:</summary>

* Elemento de la tarjeta de red
* Elemento de la tarjeta gráfica
* Elemento de la tarjeta de sonido
* Elementos de dispositivos PCI
* Elemento de la cámara
* Elemento de batería
* Elemento de suministro de energía
* Componente de la placa base
* Elemento de firmware
* Elemento del procesador
* Elemento de control
* Elemento del chasis
* Elemento de componente genérico
* Elemento de la tarjeta SIM
</details>Elemento del sensor
*  Elemento de memoria
* Elemento del disco duro

*

* **Restringir la gestión de los monitores**
* **Restringir la gestión de dispositivos**
* **Restringir la gestión telefónica**
* **Restringir la gestión de impresoras**: Cuando se crea un dispositivo manualmente, el usuario se le pide que elija el tipo de gestión (unidad o global). La gestión global importa un elemento solo una vez, a diferencia de la gestión por unidad, que lo importa tantas veces como se utilice. Por ejemplo, una impresora compartida por varios usuarios o un monitor conectado a un interruptor de pantalla. Posteriormente, un equipo gestionado por unidad puede cambiar al modo de gestión global. Es posible restringir el tipo de gestión según el equipo.