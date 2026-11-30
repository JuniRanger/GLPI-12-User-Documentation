> Para consultar el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles añadiendo `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/rules/business-rules-for-changes-and-problems.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Reglas de negocio para cambios y problemas

En GLPI, aunque la gestión de Ticket (Incidentes y Solicitudes) se beneficia enormemente de las reglas automáticas, los otros dos pilares de la gestión de servicios ITIL —Problemas y Cambios— tienen su propio motor de reglas de negocio.

Aunque estas Entidades abordan diferentes desafíos estratégicos, sus reglas de asignación y procesamiento comparten la misma filosofía, interfaz y mecanismos que los tickets.

## Objetivo

El objetivo principal es automatizar la cualificación y el enrutamiento de los procesos pesados del departamento de TI:

1. **Estandarizar la categorización**: Garantizar que un problema de infraestructura o un cambio de producción se dirija inmediatamente al equipo correcto.
2. **Normalizar el impacto y la urgencia**: Calcular automáticamente la prioridad de soporte en función de los elementos afectados.
3. **Asignar a los aprobadores y gestores adecuados**: Asignar directamente comités de validación (CAB - Change Advisory Board) o expertos de N3 según la naturaleza del caso.

***

## Ejemplos concretos de aplicación

#### Ejemplo A: Enrutamiento automático de cambios mayores

* **Criterio:** `Urgency` *es* `Very High` Y `Impact` *es* `Very High`
* **Acciones:**
  * `Assigned to (Group)` > Comité de Validación (CAB)
  * `Status` > Pendiente de validación

#### Ejemplo B: Manejo de problemas de infraestructura

* **Criterio:** `Category` *contiene* `Network/Backbone` O `Associated Element` *es un* `Physical Server`
* **Acciones:**
  * `Assigned to (Group)` > N3 Infrastructure Support
  * `Priority` > Major

***

El criterio y las acciones son idénticos a los de los tickets. Consulte las reglas de negocio para los tickets.

<a href="https://app.gitbook.com/s/qmRzI15ndDbFHGd5BnM4/rules/business_rules_for_tickets" class="button secondary" data-icon="circle-exclamation">Ver Reglas de negocio para los tickets</a>

!!! tip
    **Erden de evaluación**: Las reglas se leen de arriba hacia abajo. Coloque las reglas más específicas en la parte superior de la lista.