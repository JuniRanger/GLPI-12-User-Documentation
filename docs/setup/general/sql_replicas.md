[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/sql_replicas.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Réplicas SQL

GLPI puede configurarse para utilizar bases de datos de réplica en algunos casos, con el fin de mejorar el rendimiento.

Esta pestaña solo es visible si la opción ha sido habilitada en [pestaña del sistema](https://help.glpi-project.org/glpi-12/setup/general/system.md).

![View SQL Replication](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/11MDWjc06ujfyXvtbT17/replication_sql.png)

Para activar la gestión de réplicas, simplemente debe completar los parámetros de conexión. Se recomienda utilizar una cuenta de acceso que tenga únicamente privilegios de lectura en la base de datos.

Puede utilizar varias réplicas separándolas con un `dbhost`espacio en blanco**. Como resultado en la configuración**db_archivo slave.php, el _ El parámetro será un array.

También se puede agregar un puerto específico.

!!! warning
    Si utiliza múltiples réplicas, la configuración se aplicará a todas ellas.

Las réplicas SQL se utilizarán en al menos los siguientes casos:

* El servidor principal no se puede alcanzar. En este caso, GLPI cambiará al modo de solo lectura.
* Generar informes para reducir la carga en el servidor principal.

También es posible utilizar réplicas para el motor de búsqueda, dependiendo de la opción elegida.

* **Nunca**
* **Si se sincronizan (todos los cambios)** GLPI verificará la sincronización y utilizará la réplica si todos los cambios se han replicado.
* **Si se sincroniza (el usuario actual realiza cambios)** GLPI verificará la sincronización y utilizará la réplica si todos los cambios realizados por el usuario actual se han replicado. Si se utiliza una cuenta de solo lectura, siempre se utilizará la réplica.
* **Si se trata de una cuenta sincronizada o de solo lectura** GLPI verificará la sincronización y utilizará la réplica si todos los cambios se han replicado. Si se utiliza una cuenta de solo lectura, siempre se utilizará la réplica.
{% hint style="danger" %}* Siempre**

**
Cuando **siempre** utilizando el réplica, es posible que los resultados sean **desactualizado**. Se debería considerar una opción diferente antes de esta.
{% endhint %}

!!! info
    La configuración de replicación de su base de datos no es gestionada por GLPI. Todavía debe configurarla utilizando las herramientas adecuadas para su sistema de gestión de bases de datos.


---