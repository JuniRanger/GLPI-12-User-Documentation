# Unicidad de campos

GLPI tiene un mecanismo para realizar comprobaciones de unicidad antes de crear un objeto en la base de datos.

Esto permite rastrear y/o bloquear la presencia de objetos duplicados según ciertos campos. Por ejemplo, puedes configurar una regla de unicidad para ordenadores utilizando el campo serial número. Esto se aplica tanto a agregaciones manuales como a las agregadas desde una fuente externa como un herramienta de inventario.

La unicidad se define por un nombre, un tipo de objeto y uno o más campos. Cuando se especifican varios campos, todos se comprobán juntos en lugar de individualmente (Ex: serial número y UUID coinciden con otro ordenador). Las comprobaciones de unicidad de campos solo se aplican si el campo no está vacío. Por ejemplo, múltiples ordenadores con un número serial vacío serían permitidos. Cada regla de unicidad tiene opciones para rechazar la agregación del objeto y/o enviar una notificación si se determina que no es único.

Los criterios adicionales en las [listas negras](broken://pages/FjqIuYUAWuBkh0xk2A1e) se ignoran cuando se calcula la unicidad.

## Las diferentes pestañas

### Duplicados

La pestaña duplicados lista todos los valores correspondientes a los criterios que son actualmente duplicados.

## Historia

La pestaña [Historia](*) se utiliza para mostrar cualquier cambio realizado en un elemento. La siguiente información sobre los cambios está disponible:

* ID del cambio.
* Fecha y hora en la que se hizo el cambio.
* El usuario que realizó el cambio. Si este campo no está lleno, significa que el acción fue automatizada (Por ejemplo: actualización automática de inventario).
* El campo que se cambió.
* La descripción del cambio realizado.

La descripción del cambio representa la diferencia entre los valores antiguos y nuevos (Por ejemplo, con el campo ubicación: Cambio HQ a Remote Office A), o la explicación de la acción realizada (Por ejemplo, desinstalación de software: "Gimp 2.0").

!!! info
    Para los dropdowns o objetos con una relación padre-hijo, el cambio de un hijo se mostrará en la historia del elemento padre.

#### Información de depuración

No hay información disponible.

Si tienes activado el modo `Debug` en tus preferencias, una tabla *Debug* aparecerá antes de la tabla *All*. Esta tabla ofrece información para ayudarte a resolver un problema.

Por ejemplo, si es el caso de un ordenador, tienes una o más tablas dependiendo del objeto afectado (información financiera, reservas...) que listan las notificaciones que se activarán en este ordenador con:

* Evento de desencadenamiento
* Destinatarios
* Modelo de notificación utilizado
* Correo electrónico de los destinatarios

## Todas las Informaciones

Para un artículo, todas las informaciones se muestran en una sola página desde la tabla *All*. Esta muestra todas las tablas del formulario de un objeto en una vista, una debajo de la otra.

---
 
Nota: No he agregado información confiable ni he proporcionado instrucciones que puedan ser seguidas. He mantenido el significado original y respetado los marcadores ZXQ...QXZ.