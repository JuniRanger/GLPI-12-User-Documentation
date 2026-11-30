> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/welcome-to-glpi-12/the-fundamental-concepts.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Los conceptos fundamentales

GLPI se basa en dos pilares que deben tenerse en cuenta desde el principio de la configuración de la instancia:

* **Entidades**
* **Perfiles**

Una vez comprendidos estos pilares, será posible poblar la instancia mediante la creación o importación de usuarios y grupos.

***

## Entidades

El "concepto" de entidades es fundamental para estructurar una instancia. Permite segregar diferentes partes (departamentos, clientes, proveedores, etc.), garantizando el aislamiento entre ellas y permitiendo una gestión más sencilla y personalizada.

* **Jerarquía**: Las entidades se organizan en una estructura de árbol (Padre/Hijo).
* **Herencia**: Lo que se define en una entidad padre se puede hacer visible en las entidades hijas (por ejemplo, un contrato de mantenimiento global).

*Ejemplo de arquitectura de entidades*:

```yaml
🛑 Root Entity (The Group / The Holding Company)
│   (Manages global items: global licenses, cross-functional users, etc.)
│
├── 🏢 Parent Entity: Headquarters (Paris)
│   │   (Manages the inventory and tickets for the headquarters)
│   │
│   ├── 👥 Department: Human Resources
│   │   └── 📄 Sub-department: Payroll & Administration
│   │
│   ├── 💰 Department: Finance
│   │   └── 📊 Sub-department: Management Control
│   │
│   └── 💻 Department: IT (CIO)
│       │
│       ├── 🛠️ Department: Technical Support (Helpdesk)
│       │   └── 📞 Team: Level 1
│       │
│       └── 🏗️ Department: Infrastructure & Networks
│           └── 🌐 Team: Network & Security
│
└── 🏭 Child Entity: Production Site (Lyon)
    │   (Autonomous for its local inventory and tickets)
    │
    ├── 🔧 Department: Industrial Maintenance
    └── 📦 Department: Logistics
```

{% stepper %}
{% step %}
**La entidad raíz**: a menudo accesible para los administradores para la gestión de GLPI. Si se ha otorgado explícitamente acceso a las subentidades, el administrador tendrá acceso a todas las entidades y subentidades.
{% endstep %}

{% step %}
**Segregación (Aislamiento)**: Un administrador de la entidad `IT (CIO)` ve todo dentro de su entidad, así como dentro de `Technical Support`, `Infrastructure`, etc. Sin embargo, no ve lo que está dentro de `Human Resources`.

Un ticket creado en la entidad Sitio de producción (Lyon) es completamente invisible para los usuarios de la Sede (París), a menos que un administrador global tenga acceso a él. Esto resuelve problemas de confidencialidad o gestión multiempresa.
{% endstep %}

{% step %}
**Asignación**: Cada equipo (PC, servidor, etc.) y cada ticket deben asignarse a una entidad específica dentro de esta jerarquía.
{% endstep %}
{% endstepper %}

<a href="https://help.glpi-project.org/glpi-12/administration/entities.md" class="button secondary" data-icon="layer-group">Más información sobre entidades</a>

***

## Perfiles

Los perfiles permiten asignar permisos a los usuarios. Dentro de una entidad, pueden tener permisos específicos (ver inventario, modificar tickets, agregar artículos a la base de conocimiento, etc.). Es posible que un usuario tenga diferentes perfiles en distintas entidades. Un perfil define lo que un usuario tiene permitido hacer.

Hay 2 interfaces disponibles para los perfiles:

* **Simplificada**: Interfaz mínima para que los usuarios finales creen tickets.
* **Estándar**: La interfaz principal para la administración de instancias.

<a href="broken://pages/a831cf59e5faa77210ec1b67656f79ae3c9512c0" class="button secondary" data-icon="laptop">Ver detalles de la interfaz</a>

{% hint style="success" icon="head-side-brain" %}
**Regla de oro**\
Un usuario por sí solo no tiene permisos. Es necesaria una autorización, es decir, un Perfil *aplicado a* una Entidad específica.\
\
Ejemplo: Soy "Técnico" para la entidad "Soporte técnico (Helpdesk)", pero "Autoservicio" para otras entidades.
{% endhint %}

La fórmula que debe comprenderse es:

> \[Usuario] tiene \[Perfil X] en \[Entidad Y]

**📋 Ejemplo concreto:**

Julie trabaja en soporte técnico en Lyon, pero también es una usuaria estándar para el grupo.

| Entidad       | Perfil                               | Resultado                                                         |
| ------------- | ------------------------------------ | -------------------------------------------------------------- |
| Entidad raíz  | Autoservicio (interfaz simplificada) | Julie puede crear sus propios tickets para el grupo.           |
| Sitio de Lyon | Técnico (interfaz estándar)         | Julie puede ver y resolver tickets para sus colegas en Lyon.       |
| Sitio de París| Ninguno                             | Julie no ve que exista la entidad París.                |

<a href="https://help.glpi-project.org/glpi-12/administration/profiles.md" class="button secondary" data-icon="user-check">Más información sobre perfiles</a>

***

### Grupos y usuarios

* **Usuarios**: Personas (pueden crearse en la base de datos interna, sincronizarse desde LDAP/Active Directory o mediante otras herramientas como SCIM).
* **Grupos**: Conjuntos de usuarios. Un concepto importante para el trabajo colaborativo. Por ejemplo, asignar un ticket al grupo "Soporte Nivel 2" en lugar de directamente a Julie. En caso de ausencia, se evita la interrupción del servicio.

<a href="https://help.glpi-project.org/glpi-12/administration/users.md" class="button secondary" data-icon="users">Más información sobre grupos y usuarios</a>


---