> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/appliance.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Aplicaciones

Las aplicaciones en GLPI se refieren al software y las aplicaciones gestionadas dentro de la herramienta GLPI. Esto incluye todas las soluciones de software instaladas en las máquinas de los usuarios, servidores y otros dispositivos dentro de la organización. Las aplicaciones pueden incluir aplicaciones de oficina, software empresarial, sistemas operativos, utilidades, etc.

![General view appliance](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/blOWwW0fs0jmpxR3cRgM/appliance.png)

## Los campos básicos

* Nombre
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Grupo a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Número de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_username.md)
* [Usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_user.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)
* **Entorno del dispositivo**: el entorno de la aplicación indica si la aplicación está en producción, aceptación, preproducción, etc. Este campo se puede adaptar, por supuesto, a sus necesidades.
* **Imágenes**: puede agregar una imagen para su dispositivo.

***

## Tipo de dispositivo

El tipo de dispositivo se utiliza para definir el contexto del dispositivo (VOIP, EDM, etc.). Puede seleccionar el tipo de aplicación en la lista desplegable o agregar uno nuevo directamente haciendo clic en el **+**.

![Add a new type of appliance](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/MkVj2VezkQGv4DlvKdd8/appliance-add-type.png)

***

## Análisis de impacto

El análisis de impacto permite elaborar un diagrama de infraestructura que muestra las dependencias y los impactos en caso de pérdida de equipos. Esto se puede guardar y exportar

<a href="https://help.glpi-project.org/glpi-12/tabs/impact_analysis.md" class="button secondary">Ir a Análisis de impacto</a>

***

## Elementos <a href="#elements" id="elements"></a>

Esta pestaña muestra los elementos de GLPI vinculados a este presupuesto, así como su valor.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de gestionar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* realizar un inventario de todos los contratos relacionados con los Activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y seguir la renovación de contratos.
* Documentos

La pestaña [documento](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Go to Documents</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña 'Gestión' en el formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Go to Management</a>

***

## Certificados

Vincule un certificado a su registro. Puede administrar los certificados en **`Management`** > **`Certificates`**

<a href="https://help.glpi-project.org/glpi-12/management/certificates.md" class="button secondary">Go to Certificates</a>

***

## Dominios

Puede adjuntar Dominios a su computadora. Los dominios también están vinculados a otros objetos como registros, problemas, etc.

<a href="https://help.glpi-project.org/glpi-12/management/domains.md" class="button secondary">Go to Domains</a>

***

## Base de conocimiento

Muestra una lista de todos los artículos de la base de conocimiento relacionados con el material.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

## Proyectos

Esta pestaña enumera todos los proyectos vinculados al software. Aquí solo puedes agregar un proyecto que ya exista.

<a href="https://help.glpi-project.org/glpi-12/tools/projects.md" class="button secondary">Ir a Proyectos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo de objeto GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/setup/external_links.md" class="button secondary">Ir a Enlaces externos</a>

***

## Notas

La nota te permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

El *History* tab se usa para mostrar cualquier cambio realizado en un elemento. La siguiente información sobre los cambios está disponible:

* ID del Cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó de forma automática (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde el tab *All*. Esto muestra todos los tabs del formulario de un objeto en una sola vista, uno debajo del otro.

***


---