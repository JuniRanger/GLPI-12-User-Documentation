> Para consultar el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/administration/rules/rules-for-assigning-a-category-to-software.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Reglas para asignar una categoría al software

## Reglas para asignar una categoría al software

Estas reglas permiten la clasificación automática de las aplicaciones inventariadas por el sistema en categorías funcionales (por ejemplo, *Office*, *Security*, *DBMS*, *Graphics*).

Beneficios principales:

* **Claridad del catálogo y legibilidad del inventario**: Evitan cientos de entradas de software "sin clasificar" al estructurar automáticamente el inventario de software por los principales dominios de aplicación.
* **Gestión de licencias simplificada**: Facilitan el seguimiento del cumplimiento al permitir filtrar rápidamente el software sujeto a políticas estrictas (como bases de datos o herramientas de creación) en comparación con las utilidades gratuitas.
* **Ahorro de tiempo y automatización**: La categoría se aplica al importar la máquina mediante el agente, lo que evita que el equipo de TI tenga que reclasificar manualmente cada software recién detectado.
* **Análisis e informes**: Proporcionan a los gerentes de TI indicadores precisos para analizar la distribución del inventario (por ejemplo, conocer la proporción de herramientas de seguridad frente a las aplicaciones de negocio).

### Criterios disponibles

| Nombre                    | Clave                | Operador                                                                                                                                                                                                  |
| ----------------------- | ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Categoría de herramienta de inventario | `_system_category` | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regular expression does not match`, `exists`, `does not exist`, `is under`, `is not under` |
| Comentarios                | `comment`          | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regular expression does not match`, `exists`, `does not exist`, `is under`, `is not under` |
| Software                | `name`             | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regular expression does not match`, `exists`, `does not exist`, `is under`, `is not under` |
| Publicador               | `manufacturer`     | `is`, `is not`, `contains`, `does not contain`, `starting with`, `finished by`, `regular expression matches`, `regular expression does not match`, `exists`, `does not exist`, `is under`, `is not under` |

### Acciones disponibles

| Nombre          | Clave                     | Operador                                |
| ------------- | ----------------------- | --------------------------------------- |
| Categoría      | `softwarecategories_id` | `assign`, `assign the value from regex` |
| Ignorar importación | `_ignore_import`        | `assign`                                |


---