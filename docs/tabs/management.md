[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/tabs/management.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
![Management screen](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2F29hnrSNcFbzFvfIuLKb5%2Fmangement-financial-view.png?alt=media\&token=f4050726-6a56-49c6-ab47-698f9f319842)Gestión

Gestión de la información financiera y administrativa; esta información es visible en la pestaña "Gestión" del formulario del elemento.


# 

Por defecto, esta gestión está desactivada. Es posible activar la información financiera en cualquier tipo de objeto del inventario utilizando el enlace en *Gestión* pestaña de los detalles del material.

![Enable management](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FNwAWqL9cCjtQNoSJf4Rt%2Fenable-mangement-financial.png?alt=media\&token=50af180a-5639-42c0-96d7-92f6693b3ddd)

!!! info
    Es posible activar la información administrativa y financiera proveniente de acciones masivas en un conjunto de elementos (ordenador, monitor, etc.).

!!! info
    Es posible activar la información administrativa y financiera tan pronto como se crea un elemento. Consulte la opción "Habilitar información administrativa y financiera predeterminada" en `Setup``General``Asset tab` > ****** > ******.

    <img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FCyIZMFkgwtILID1e6kbT%2Fenable-mangement-financial-all.png?alt=media&amp;token=8e1fdd03-166a-4040-8bc6-23e0132ea63f" alt="" data-size="original">

!!! tip
    El formato de fecha esperado se configura en `Setup``General``Default values` > `Date format`**** > ****** ​​> ******

***

La información financiera consta de los siguientes elementos:

## Ciclo de vida

* Fecha de pedido
* Fecha de compra
* Fecha de entrega
* Fecha de implementación
* Fecha del último inventario físico
* Fecha de la reforma

***

## Información financiera y administrativa

[](Proveedorhttps://help.glpi-project.org/glpi-12/management/suppliers.md: Tercero que vendió el equipo. Ver )Gestión de proveedores* ****. Los proveedores se gestionan a través del menú. **Gestión > Proveedores**.
* **Número de pedido** Número del pedido del equipo.
* **Número de activo**.
* **Número de factura**Número de factura de equipo.
* **Nota de entrega**: nota de entrega para el equipo.
* **Valor**: costo del equipo.
* **Valor de la extensión de la garantía**: el coste de la extensión de la garantía, pero preferiblemente utilizar contratos.
* **Valor neto de la cuenta**: este es el cálculo automático del valor bruto de un activo, menos la cantidad de depreciación.
* **Tipo de depreciación**: elección del tipo de depreciación entre lineal y decreciente.
* **Período de depreciación**: período de depreciación expresado en años.
* **Coeficiente de depreciación**: coeficiente aplicado a un tipo de depreciación lineal para obtener los valores del tipo de depreciación de saldo decreciente. Por lo tanto, solo se utiliza si el tipo de depreciación es de saldo decreciente.
* **Costo total de propiedad (valor + cantidad de intervenciones)**: el coste total de propiedad, que incluye todos los elementos que componen un producto facturado.
[](Presupuestohttps://help.glpi-project.org/glpi-12/management/budgets.md: el presupuesto en el que se compró este equipo. Ver )Gestionar el presupuesto* ****.
* **Fecha de pedido**: fecha en la que se solicitó el material.
* **Fecha de compra**: fecha en la que se adquirió el equipo.
* **Fecha de entrega**: fecha en la que se entregó el equipo.
* **Fecha de inicio**: fecha en la que se puso el equipo en funcionamiento.
* **Fecha del último inventario físico**: fecha del último inventario físico del equipo.
* **Comentarios**.
* **Costo total de propiedad mensual**: Costo total de propiedad dividido por el número de meses entre la fecha actual y la fecha de compra del equipo.

***

## Información sobre la garantía

* **Fecha de inicio de la garantía**: fecha en la que comienza la garantía del equipo
* **Información de garantía**: texto que califica la garantía

Período de garantía: duración de la garantía expresada en meses

: Si se establece una fecha de inicio de la garantía y un período de garantía, aparecerá la información "Vence el" con una fecha en rojo si es anterior a la fecha actual

Todas las fechas definidas pueden gestionarse automáticamente en función de los cambios en el estado del equipo. También se pueden copiar algunas fechas de otra fecha. Toda esta configuración se realiza por \[entidad](administración)._entidad_delegación.dita).

***

## Consejos

GLPI le permite configurar una notificación sobre la fecha de vencimiento de la garantía del hardware. Esto se puede configurar por entidad en [gestión de notificaciones](#configure_notifications) para definir los modelos y destinatarios utilizados y en [la administración de entidades](https://help.glpi-project.org/glpi-12/administration/entities.md) para habilitar o deshabilitar esta función, defina los valores predeterminados y anticipe el envío de la notificación, si es necesario.

GLPI puede realizar un cálculo simple del valor neto en libros, basado en la depreciación lineal o en el método de la tasa de depreciación decreciente. Para ello, se debe ingresar cierta cantidad de información (valor, fecha, etc.). El usuario también debe ingresar la fecha del año fiscal en la configuración general.

La visualización de la información financiera para cada tipo de equipo depende del perfil del usuario que ha iniciado sesión.