> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/licenses.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Licencias

La gestión de licencias en GLPI permite administrar las licencias de software:

* Inventariar licencias, con enlaces al software inventariado en GLPI;
* Seguir las instalaciones de licencias en todos los Activos;
* Vincular las licencias a la gestión financiera;
* Anticipar y seguir la renovación de licencias.

!!! info
    Una licencia no puede existir en GLPI sin un software asociado a la licencia al crearla.

    La gestión de licencias no está automatizada, se requiere un seguimiento humano para la actualización de la información.

![Characteristics of a license](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/7XKe8jssvFOVvSwbKhZO/licenses.png)

!!! info
    Es posible utilizar [plantillas para generar este objeto](https://help.glpi-project.org/glpi-12/overview/template-management-in-glpi.md).

## Descripción de campos específicos

* **Como hijo de**: permite especificar si la licencia depende de otra licencia;
* **Versión en uso**: la versión del software asociado con la licencia;
* **Versión de compra**: la versión de compra, que puede diferir de `Version in use`; si es diferente, este campo lo indica;
* **Número**: el número máximo de usos de la licencia por parte de los Activos;
* **Permitir exceso de cuota**: permite o no el desbordamiento del número máximo configurado en el campo `Number`;
* **Fecha de expiración**: fecha de expiración de la licencia, útil para configurar alertas y anticipar la renovación.

***

## Licencias

Esta pestaña enumera todas las licencias declaradas como hijas de esta licencia.

!!! info
    Algunas licencias se pueden obtener por paquete o por grupo; vincularlas mediante una relación hijo/padre permite declararlo.

![List of child licenses](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/6C0HerVW111Ak6jhq207/licenses-child.png)

Para agregar una licencia hija, debe crear una licencia desde el software e ingresar la licencia padre en el campo **como hijo de**.

![Add license child](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WrdGrw7Yk3jS6m7XhPfv/licenses-child-add.png)

Para desvincular/modificar/eliminar un hijo/padre, puede modificar la entrada en este mismo campo

***

## Resumen

Esta pestaña enumera todos los tipos y entidades de elementos vinculados a esta licencia.

!!! info
    El número de instalaciones debe verificarse cuidadosamente con el campo `Number` de la licencia.

    La creación de un vínculo entre un activo y la licencia se realiza en la pestaña `Softwares` del activo.

![Summary of item types linked to the license](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/1cEV4nTf0vx7WFkTgqfG/licenses-summary.png)

***

## Elementos

Esta pestaña detalla cada elemento vinculado a la licencia.

![List of items linked to the license](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/vEhkDkK8KbFD7j0t07g1/licenses-elements.png)

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>

***

## Gestión

Gestión de la información financiera y administrativa, esta información es visible en la pestaña 'Gestión' del formulario de la computadora.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Gestión</a>

***

## Contratos

GLPI admite la gestión de contratos, para administrar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y seguir la renovación del contrato.
* Documentos

La pestaña [documento](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Base de conocimiento

Enumera todos los artículos de la base de conocimiento relacionados con el material.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

## Notas

La pestaña *Notas* proporciona un campo de texto libre para almacenar información adicional. Las notas se muestran en el orden de su creación. También puede agregar un documento.

<a href="https://help.glpi-project.org/glpi-12/tabs/notes.md" class="button secondary">Ir a Notas</a>

***

## Certificados

Esta pestaña permite adjuntar un certificado presente en GLPI a la licencia.

<a href="https://help.glpi-project.org/glpi-12/management/certificates.md" class="button secondary">Ir a Certificados</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está relleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática del inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo ubicación: Cambio Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para listas desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Todo

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---