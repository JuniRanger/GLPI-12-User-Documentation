> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/tabs/statistics.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Estadísticas

Con las estadísticas, es posible ver todas las etapas del procesamiento de un Ticket en una vista de lista.

Estas estadísticas toman en cuenta lo siguiente:

* Fecha de apertura;
* TTO (Tiempo para tomar el caso);
* TTR (Tiempo para resolver);
* Fecha de resolución (cambio al estado cerrado);
* Diferentes tiempos:
  * Tomar en cuenta;
  * Resolución;
  * Pendiente;

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/zFPuPx0RjaUebayiYkw3/statistics_ticket.png" alt=""><figcaption><p>Estadísticas de Ticket</p></figcaption></figure>

Si no se cumplen los SLA, la línea correspondiente (TTO o TTR) se resaltará en rojo.

<div align="left"><figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Iufdz9pMi8270pVtAKcJ/statistics_ticket_sla.png" alt=""><figcaption><p>SLA vencido</p></figcaption></figure></div>

También puede obtener estadísticas más exhaustivas (gráficos, ticket por grupo, durante un período determinado, etc.) sobre todos sus tickets utilizando la pestaña [statistics ](https://help.glpi-project.org/glpi-12/assistance/statistics.md) en el módulo **assistance**.


---