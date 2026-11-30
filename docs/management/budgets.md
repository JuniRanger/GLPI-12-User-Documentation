> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles añadiendo `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/budgets.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Presupuestos

Un presupuesto en GLPI se define mediante una cantidad y un período de tiempo. Otros elementos de GLPI se pueden adjuntar a este presupuesto y, al proporcionar su valor, modificarán la cantidad disponible del presupuesto.

La creación de un presupuesto en GLPI habilita la funcionalidad de gestión administrativa y financiera para todos los demás elementos de GLPI.

Es posible seguir la evolución de un presupuesto mediante el seguimiento del valor de cada elemento adjunto.

!!! info
    ¡Adjuntar un elemento de GLPI a un presupuesto se realiza a través de la pestaña `Management` del elemento!

!!! info
    Al mostrar un presupuesto desde una subentidad, el monto total restante del presupuesto no es visible.

    El monto total restante del presupuesto puede ser negativo si la suma de los valores de los elementos adjuntos es mayor que el monto del presupuesto.

!!! info
    Es posible usar [plantillas para generar este objeto](https://help.glpi-project.org/glpi-12/overview/template-management-in-glpi.md).

## Agregar un nuevo presupuesto

* Para agregar un nuevo presupuesto, haga clic en **+ Agregar** en la parte superior de la pantalla
* Ingrese la información requerida

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/DGSHEayX5cVKU7724XvO/budgets.png" alt=""><figcaption></figcaption></figure>

* Puede agregar un tipo de presupuesto (valor administrativo)

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/5irOiAcVFjkkXPYPIsIt/budgets-type.png" alt=""><figcaption></figcaption></figure>

!!! tip
    Puede administrar su tipo de presupuesto en **`Setup`** > **`Dropdowns`** > **`Types`** > **`Budget types`**

***

## Pestaña principal

Esta pestaña proporciona una tabla de resumen que muestra el monto gastado del presupuesto, ordenado por tipo de elemento, así como el monto total restante. No puede agregar un costo directamente desde esta pestaña. Los costos se deducen a través de las pestañas del mismo nombre en los distintos objetos de GLPI (cambios, tickets, etc.).

![Budget summary table](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/bXfHt2awU2Bz4ylnufA3/budgets-main.png)

***

## Elementos

Esta pestaña muestra los elementos de GLPI vinculados a este presupuesto, así como su valor.

Para vincular un presupuesto a un elemento, debe ir al elemento en cuestión y vincular el presupuesto deseado.

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento que ya se haya subido a GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Base de conocimiento

La pestaña *Base de conocimiento* se utiliza para mostrar o agregar artículos vinculados de la base de conocimiento.

<a href="https://help.glpi-project.org/glpi-12/tabs/knowledgebase.md" class="button secondary">Ir a Base de conocimiento</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo del objeto GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *Historial* se usa para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor anterior y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar de Sede Central a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para menús desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *Todo*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---