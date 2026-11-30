> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/domains.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Dominios

La gestión de dominios en GLPI permite administrar dominios (es decir, dominios de Internet) y registros de dominios:

* Inventario de nombres de dominio;
* Inventario de registros de dominio;
* Anticipación y seguimiento de la renovación de nombres de dominio;
* Integración de dominios en la gestión financiera de GLPI;
* Vinculación de Activos a dominios;
* Inclusión de dominios y registros en la asistencia de GLPI.

!!! info
    El acceso a la lista de dominios `Records` se realiza a través de la lista de `Domains`.

    <a href="https://help.glpi-project.org/glpi-12/management/tabs/domains_records.md" class="button secondary">Ir a los registros de dominios</a>

***

## Dominio

Un objeto `Domain` representa un dominio de Internet, con su nombre, fecha de expiración... Este objeto se puede adjuntar a otros objetos en la asistencia de GLPI (ticket, Problema, Cambio).

![View of domain in GLPI](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Y1rjea186nkWlNO6edVT/domains.png)

***

## Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Este se puede guardar y exportar.

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir al Análisis de impacto</a>

***

### Registros

Esta pestaña permite crear o seleccionar un registro de dominio para asociarlo con el dominio. Para obtener más información, vaya a [registros de dominios](https://help.glpi-project.org/glpi-12/management/tabs/domains_records.md)

![List of attached records](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/ixM9GUNyV0U3AqW3xyLt/recordslist-domains.png)

<a href="https://help.glpi-project.org/glpi-12/management/tabs/domains_records.md" class="button secondary">Ir a los registros de dominios</a><br>

***

## Elementos <a href="#elements" id="elements"></a>

Esta pestaña muestra los elementos de GLPI vinculados a este presupuesto, así como su valor.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a los elementos</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña 'Gestión' del formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Tickets

Ver todos los tickets vinculados al elemento.

<a href="https://help.glpi-project.org/glpi-12/tabs/tickets-list.md" class="button secondary">Ir a Tickets</a>

***

## Problema

Esta pestaña se refiere a todos los problemas relacionados con hardware. Los problemas también se pueden vincular a tickets, proyectos, etc. Esto le permite tener un escenario completo cuando sea necesario.

<a href="https://help.glpi-project.org/glpi-12/tabs/problems.md" class="button secondary">Ir a Problema</a>

***

## Cambio

Cambio enumera todos los cambios relacionados con un material. Desde esta pestaña no puede vincular un cambio directamente, puede hacerlo desde **`Assistance`** > **`Changes`** > **`Items`**. Puede crear un nuevo cambio desde esta página, el cual se vinculará al material que haya seleccionado.

<a href="https://help.glpi-project.org/glpi-12/tabs/changes.md" class="button secondary">Ir a Cambios</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de gestionar tipos de contrato como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar los contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.
* Documentos

La pestaña [documento](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo de objeto GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Certificados

Vincule un certificado a su registro. Puede administrar los certificados en **`Management`** > **`Certificates`**

<a href="https://help.glpi-project.org/glpi-12/management/certificates.md" class="button secondary">Ir a Certificados</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los menús desplegables u objetos con una relación padre/hijo, la modificación de un elemento hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---