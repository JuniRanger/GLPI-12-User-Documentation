> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/certificates.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Certificados

La gestión de certificados en GLPI permite:

* Crear un inventario de todos los certificados de la organización;
* Seguir la instalación de certificados en los Activos;
* Incluir certificados en la gestión financiera de GLPI;
* Anticipar y seguir la renovación de certificados.

![Main fields of a certificate](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/75sNACAPi0XXEXZghyTL/certificates.png)

!!! info
    Es posible utilizar [plantillas para generar este objeto](https://help.glpi-project.org/glpi-12/overview/template-management-in-glpi.md).

## Lista de campos básicos

* Nombre
* [Estado](https://help.glpi-project.org/glpi-12/tabs/common_fields/status.md)
* [Ubicación](https://help.glpi-project.org/glpi-12/tabs/common_fields/location.md)
* [Técnico a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/technician_in_charge.md)
* [Grupo a cargo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group_in_charge.md)
* [Número de nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_username.md)
* [Número de serie](https://help.glpi-project.org/glpi-12/tabs/common_fields/serial_number.md)
* [Nombre de usuario alternativo](https://help.glpi-project.org/glpi-12/tabs/common_fields/alternate_user.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Usuario](https://help.glpi-project.org/glpi-12/tabs/common_fields/user.md)
* [Grupo](https://help.glpi-project.org/glpi-12/tabs/common_fields/group.md)
* [Fabricante](https://help.glpi-project.org/glpi-12/tabs/common_fields/manufacturer.md)
* [Número de inventario](https://help.glpi-project.org/glpi-12/tabs/common_fields/inventory_number.md)
* [Comentarios](https://help.glpi-project.org/glpi-12/tabs/common_fields/comments.md)

## Descripción de campos específicos

* **Fabricante (CA raíz)**: Esta lista desplegable le permite seleccionar el fabricante del certificado;
* **Tipo de certificado** :
* **Autofirmado**: Indica si el certificado está autofirmado;
* **Nombre DNS**: El prefijo del nombre de dominio asociado con el certificado (por ejemplo, si el nombre de dominio es `server.mycompany.com`, el nombre DNS es `server`);
* **Sufijo DNS**: El sufijo del nombre de dominio asociado con el certificado (por ejemplo, si el nombre de dominio es `server.mycompany.com`, el sufijo DNS es `mycompany.com`);
* **Fecha de expiración**: Fecha de expiración del certificado, útil para configurar alertas y anticipar la renovación;
* **Comando utilizado**: Puede almacenar el comando del sistema que generó el certificado;
* **Solicitud de certificado (CSR)**: Puede almacenar el comando del sistema que generó el archivo CSR;
* **Certificado**: Puede almacenar los datos contenidos en el archivo CRT (PEM).

***

## Elementos <a href="#elements" id="elements"></a>

Esta pestaña muestra los elementos de GLPI vinculados a este presupuesto, así como su valor.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>

***

## Dominios

Puede adjuntar Dominios a su equipo. Los dominios también están vinculados a otros objetos como registros, Problemas, etc.

<a href="https://help.glpi-project.org/glpi-12/management/domains.md" class="button secondary">Ir a Dominios</a>

***

## Gestión

Gestión de información financiera y administrativa, esta información es visible en la pestaña 'Gestión' del formulario del equipo.

<a href="https://help.glpi-project.org/glpi-12/tabs/management.md" class="button secondary">Ir a Información financiera y administrativa</a>

***

## Contratos

GLPI admite la gestión de contratos, con el fin de administrar tipos de contratos como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* hacer un inventario de todos los contratos relacionados con los Activos de la organización
* integrar contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.
* Documentos

La pestaña [document](https://help.glpi-project.org/glpi-12/management/documents.md) le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.) Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/contracts-1.md" class="button secondary">Ir a Contactos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.) Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="https://help.glpi-project.org/glpi-12/tabs/notes.md" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *History* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó de forma automática (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor anterior y el nuevo (Por ejemplo, con el campo de ubicación: Cambio de HQ a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *All*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---