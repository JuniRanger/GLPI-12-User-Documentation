> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/data-centers.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Centros de datos

La gestión de centros de datos en GLPI, más precisamente la gestión de salas de servidores y racks, permite:

* Crear un inventario de centros de datos, salas y racks de la organización;
* Incluir los centros de datos en la gestión financiera de GLPI;
* Utilizar otros módulos para la gestión de centros de datos, en particular el módulo `Assets` que proporciona una representación gráfica detallada de los racks.

***

## Centro de datos

El centro de datos en sí es un objeto muy simple, con un nombre y una ubicación, y solo permite agrupar salas de servidores.

![A GLPI data center](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-9d5c787104f6981f5e01766f6b0bfb1fa5f6f78f%2Fdatacenter-en.png?alt=media)

***

## Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Este se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir al Análisis de impacto</a>

***

### Salas de servidores

Esta pestaña muestra las salas de servidores asociadas al centro de datos y permite agregar nuevas salas.

![List of server rooms attached to the data center](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-0f1647737951e9b08fea2b6e42cb29ad54664c95%2Froom-server.png?alt=media)

<a href="https://help.glpi-project.org/glpi-12/management/data-centers/server-room.md" class="button secondary">Ir a las salas de servidores</a>

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---