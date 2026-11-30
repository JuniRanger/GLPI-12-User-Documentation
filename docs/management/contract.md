> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/contract.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Contratos

GLPI admite la gestión de contratos para administrar tipos de contratos tales como préstamo, mantenimiento, soporte...

La gestión de contratos permite:

* realizar un inventario de todos los contratos relacionados con los Activos de la organización
* integrar los contratos en la gestión financiera de GLPI
* anticipar y dar seguimiento a la renovación de contratos.

![Main fields of a contract](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/tRaTiOPdI5wnSE7NhHTB/contract-view.png)

* Para agregar un nuevo contrato, haga clic en **+ Agregar** en la parte superior de la pantalla

!!! tip
    Puede utilizar una [plantilla](broken://pages/urokXpwsBqN6OGeviODc) para agregar un nuevo contrato

!!! info
    Es posible recibir notificaciones para estar informado sobre eventos como la finalización de un contrato. Cuando un contrato debe renovarse expresamente, es útil recibir una notificación antes de que finalice. Para contratos periódicos, también es posible recibir notificaciones al final de cada periodo. Las notificaciones se configuran a nivel de Entidad, en el menú **Configuración > Notificaciones** para definir los modelos y el destino, y en el menú **Administración > Entidades** para habilitar la notificación, definir los valores predeterminados y una posible anticipación de la notificación.

## Descripción de campos específicos

* **Tipo de contrato**: por defecto, no hay ningún tipo de contrato definido; los tipos de contrato deben configurarse en la configuración de menús desplegables;
* **Número**: número de contrato;
* **Fecha de inicio**: fecha en la que comienza el contrato; todos los eventos basados en periodicidad se calculan utilizando esta fecha;
* **Período de contrato inicial**: si se proporcionan este campo y la fecha de inicio, aparecerá la fecha de finalización del contrato, coloreada en rojo si el contrato ha expirado;
* **Aviso**: se utiliza para activar notificaciones de alerta;
* **Número de cuenta**: se utiliza para conectar con el software de contabilidad de la empresa;
* **Período de renovación del contrato**: duración tras la cual la renovación del contrato está disponible;
* **Período de facturación**: duración entre facturas;
* **Renovación**: *Tácita* (el contrato se renueva automáticamente si ninguna de las partes lo ha finalizado) o *Expresa* (necesita acuerdo para la renovación);
* **Número máximo de elementos**: adjuntar nuevos elementos a este contrato se bloqueará cuando se supere este número;
* **Horas de soporte**: horas de soporte tal como se definen en el contrato, es posible distinguir entre días de la semana, sábados y domingos/días festivos.

***

## Costos

Esta pestaña permite definir un costo relacionado con el contrato y vinculado a un presupuesto de GLPI: el costo del contrato se imputará a este presupuesto.

![A cost associated to a contract](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-293a596be6e90edb94317d04f72d996d34bc74c5%2Fcost%20\(2\).png?alt=media)

* Para agregar un costo, haga clic en **Agregar un nuevo costo**
* Ingrese un **nombre**
* La **fecha de inicio** y la **fecha de finalización** de los costos cubiertos por el contrato
* Si ya se ha creado un **presupuesto**, selecciónelo de la lista; de lo contrario, vaya a [presupuesto](https://help.glpi-project.org/glpi-12/management/budgets.md)
* Ingrese el costo real

Todos los costos que agregue serán visibles y se sumarán en esta misma pestaña.

![total cost of expenses](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/7AK62YJBwx8n32JEAPm4/cost-total.png)

***

## Proveedores

Esta pestaña permite asociar uno o varios proveedores al contrato.

<a href="https://help.glpi-project.org/glpi-12/management/suppliers.md" class="button secondary">Ir a Proveedores</a>

***

## Elementos

La pestaña Elementos se utiliza para mostrar o agregar activos vinculados.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo de objeto de GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está completado, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática del inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los menús desplegables u objetos con una relación de padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---