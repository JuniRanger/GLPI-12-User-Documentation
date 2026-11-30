[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/notifications/template_example.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .
![Final result](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/k4quHMCt9w319RXdx6uq/final_result.png)Ejemplo de plantilla

En este ejemplo, crearemos una plantilla para notificaciones por correo electrónico de tickets.


# 

Al final, esta plantilla se puede utilizar para varios eventos relacionados con los Tickets:

* Nuevo ticket
* Añadir seguimiento
* Añadir tarea
* Resolver el ticket
* ...

***

## Crear plantilla

1. Ir a **Configuración > Notificaciones > Plantillas de notificación**
2. Haz clic en **Añadir** botón
3. Rellenar los campos
`Generic tickets with timeline`   * Nombre**: ** *por ejemplo*
`Ticket`   * Tipo**: **
`Generic template for tickets, using timeline`   * Comentarios**: ** *por ejemplo*
   * **CSS**: *Dejar en blanco por ahora*
4. Guardar para ser redirigido al modelo de traducción

***

## Datos básicos

Ahora estamos en el modo de edición de una plantilla de traducción.

`Default translation`* Idioma**: ** *Lo mínimo requerido. Veremos más adelante cómo agregar otros idiomas.*
`##ticket.action##: ##ticket.title##`<ticket\_number>Asunto* : ** **"\[GLPI*]" se añadirá automáticamente al asunto del correo electrónico*

!!! info
    \- `##ticket.action##`: la acción que provocó la notificación - `##ticket.title##`Título del ticket

* **Cuerpo del texto de correo electrónico**: *Dejar en blanco para que se complete automáticamente*
* **Cuerpo del correo electrónico en formato HTML**: *este es el campo que modificaremos principalmente en los próximos capítulos*

***

## Caso: Nuevo ticket

Comencemos agregando algunos datos básicos. Puede agregar más utilizando la función "**Mostrar la lista de etiquetas disponibles**" botón para mostrar las etiquetas disponibles.

* **Cuerpo del correo electrónico en formato HTML**:

```none
##ticket.action##: ##ticket.title##
##lang.ticket.status##: ##ticket.status##
##lang.ticket.url##: ##ticket.url##

##lang.ticket.description##:
##ticket.authors## - ##ticket.creationdate##
##ticket.description##
```

!!! info
    \- `##lang.ticket.status##`: texto "Estado" `##ticket.status##`traducido automáticamente al idioma del destinatario`##lang.ticket.url##` - `##ticket.url##`: estado del ticket - `##lang.ticket.description##`: texto "URL" `##ticket.authors##`traducido automáticamente`##ticket.creationdate##` - `##ticket.description##`: URL del ticket - *: texto "Descripción del ticket" *traducido automáticamente* - *: solicitantes de tickets *separados por ',' si hay más de uno* - *: fecha de creación del ticket - *Descripción del Ticket

***

## Caso: Agregar seguimiento, Agregar tarea, Resolver el ticket

Las tareas de seguimiento, las soluciones y los plazos son elementos de la línea de tiempo de un ticket, por lo que iteraremos sobre "timelineitems" utilizando `FOREACHtimelineitems`.

* **Cuerpo del correo electrónico en formato HTML**:

```none
##ticket.action##: ##ticket.title##
##lang.ticket.status##: ##ticket.status##
##lang.ticket.url##: ##ticket.url##

##FOREACHtimelineitems##
 ##timelineitems.author## - ##timelineitems.date##
 ##timelineitems.description##
##ENDFOREACHtimelineitems##

##lang.ticket.description##:
##ticket.authors## - ##ticket.creationdate##
##ticket.description##
```

!!! info
    \- `##FOREACHtimelineitems##`: iterar sobre todos los elementos de la línea de tiempo - `##timelineitems.author##`: autor del elemento de la línea de tiempo - `##timelineitems.date##`: fecha del elemento de la línea de tiempo - `##timelineitems.description##`: descripción del texto del elemento de la línea de tiempo - `##ENDFOREACHtimelineitems##`: fin del bucle

***

## Diseño

Por ahora, solo hemos obtenido etiquetas, pero aún no hay formato.

### Poner en negrita

`##ticket.authors##`1. Seleccionar texto: > e.g.* *
> 2. Haga clic en **Negrita** botón

### Enlace enlazable

`##ticket.url##`1. Seleccionar el texto de la URL: > e.g.* *
> 2. En el menú contextual, haga clic en **Enlace...**
`##ticket.title##`3. Rellenar el campo > URL** = **
> 4. Puede dejar los otros campos sin modificar y **Guardar**

### Añadir encabezados

`##ticket.action##: ##ticket.title##`1. Seleccionar texto: > e.g.* *
> 2. Haga clic en el **formato** menú desplegable y seleccionar **Encabezados > Encabezados 1**

### Añadir un logotipo

> 1. Sin seleccionar ningún texto, haga clic en el lugar donde desea insertar su imagen
> 2. Haga clic en **Insertar imagen** botón
> 3. Navegar para agregar su imagen
> 4. Si es necesario, puede ajustar el tamaño a través de **clic derecho** menú > **Imagen...**

### Añadir una tabla

Esta tabla nos permitirá mostrar el logotipo en la misma fila que el título del ticket y su URL.

1. Sin seleccionar ningún texto, haga clic en el lugar donde desea colocar la tabla
2. Haz clic en **Insertar tabla** botón
3. La tabla generada tiene 2 columnas y 2 filas, solo queremos una fila, así que elimine una:
   1. Haz clic derecho sobre la tabla generada
   2. Haga clic en **Fila** > **Eliminar fila**
4. Seleccione la imagen previamente añadida, para arrastrarla y soltarla en la celda izquierda.
5. Seleccione el texto de las etiquetas a continuación, para arrastrarlas y soltarlas en la celda derecha.

   ```none
   ##ticket.action##: ##ticket.title##
   ##lang.ticket.status##: ##ticket.status##
   ##lang.ticket.url##: ##ticket.url##
   ```
6. **Hacer clic derecho** en la mesa > **Propiedades de la tabla**
7. En **Avanzado**, haga clic en **Color de fondo** campo para seleccionar **Azul oscuro**
8. Haga clic en **Guardar** botón

### Cambiar los colores

Dado que el fondo de la tabla es oscuro, escribiremos en blanco para que sea más legible.

> 1. Seleccione el texto en la tabla
> 2. Haga clic en el **Color del texto** lista desplegable y seleccionar el color **Blanco**
`##IFticket.storestatus=4##`Añadir etiqueta condicional de emoji

Si el ticket está en estado pendiente, queremos mostrar un emoji.

1. Añadir 2 etiquetas de prueba: `##ENDIFticket.storestatus##` 
### 
2. **Hacer clic derecho** entre las 2 etiquetas > **Emoticono**
3. Añadir un emoticono con un nombre **Botón de pausa**

***

## Traducciones

Hasta ahora, solo hemos utilizado `##lang....##` etiquetas que se traducen automáticamente. Por lo tanto, podríamos estar satisfechos con una única traducción en **Traducción predeterminada** Idioma.

Consideremos el caso en el que tenemos usuarios que solo entienden un idioma (inglés, francés o español). Y queremos añadir un texto debajo de la URL que todos puedan entender:

* Si desea agregar más información, haga clic en los enlaces anteriores o responda directamente a este correo electrónico. *Inglés*
* Si desea agregar información adicional, haga clic en los enlaces anteriores o responda directamente a este correo electrónico. *Francés*
* Si desea añadir más información, haga clic en los enlaces anteriores o responda directamente a este correo electrónico. *Español*

1. En **Traducción predeterminada** añadimos el texto en inglés
2. Recuerde que **Guardar**
3. **Hacer clic derecho** en el campo "Cuerpo HTML del correo electrónico" > **Código fuente**
4. Seleccione todo el código **copiar** eso
5. Vuelva al encabezado del modelo haciendo clic en el **Plantillas de notificación** valor en la parte superior
6. En **Traducciones de plantillas** haga clic en **Añadir una nueva traducción** botón
7. Seleccionar idioma = **Francés**
8. **Hacer clic derecho** en el campo "Cuerpo HTML del correo electrónico" > **Código fuente**
9. **Pegar** el código copiado anteriormente
10. **Guardar** para ver el código de salida
11. Actualiza los campos:

`##ticket.action##: ##ticket.title##`>  *Asunto** = **
> * En **Cuerpo del correo electrónico en formato HTML** reemplazar el texto en inglés con el texto en francés

12. **Guardar**

Repetir los pasos del 3 al 12 para todos los idiomas útiles.

{% hint style="warning" %}**

## Avanzando con HTML y CSS

*
Ideal para personas que ya están familiarizadas con HTML y CSS.
{% endhint %}

Todo lo que hayamos hecho en el campo "Cuerpo HTML del correo electrónico" se convierte en código HTML, que puede editar a través de **clic derecho** > **Código fuente**. Por lo tanto, si está familiarizado con HTML, puede editar el código directamente. Dependiendo del caso y de sus habilidades, a veces esto es más fácil.

El siguiente código repite lo que hicimos anteriormente, separando el diseño CSS del HTML y agregando colores a los elementos de la línea de tiempo. No está explicado, es solo un ejemplo.

### Código en el campo "Cuerpo HTML del correo electrónico"

```html
<table class="header" border="0">
 <tbody>
  <tr>
   <td class="logo">
    <img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAGQAAAA3CAYAAAD6+O8NAAAAGXRFWHRTb2Z0d2FyZQBBZG9iZSBJbWFnZVJlYWR5ccllPAAABWVJREFUeNrsWz9PG1kQX5Ot0tyeUkf4GlqckjQ4ob0I8wliX3cVcHWkEIk2IXwC4BNAlLR3mCaULGXSxCeflCZWNk1OusaZQbOJsd+/eW92jU5vpKeFxX7vzfzmz2/eLkkSJUqUKFGiRIkSJcr/XhpVLzAej9tTt8rfBzRQ8kajUTDnbcElm7jFnkMzbxMuTcZXBrDuQMg2uZTRmzA6MHZgHMM4HfPkA3O9rmKOYwE9WmM/+YB7Yq61pdIhDfAiRHedrlmgLZrMz68r7mUCvtUJ2P8B2GUTrhuOEaPSIUm5ngmXxxNpR0oKAQALgX0sB34f0+gF2OkXh/Sp0uEydQABPW8LxqaHFxaUF88mfr66DxvOAxWfUUYAkExoDkyfDzwAGdjA6FB+5ObTPSq6VZCEpmbdrsDcn8dy0vWoVW1tVMA4YG7gVDuhMGtjKcOb29mwZKOuAcQLDx0y3UIXzIioHAgLO1ErUwPQ5O06UJocHfBvC4p6carJ0So5gXEP6kG/xt5JaXiJHkQzb9/yd6yFh0z2qNKhPwMIFSNXMA5hMxtVGcIgqzplAqUdwNxeMebU6VBcAwSbOgad7QMQvRt04iDhFD8p7uUSUeQYIZffAaFUtclQfp5gtCuivC02Db3eKIusVUbIFoOD7/ue3QgUdN0eJfajMurfAQZWplIDeNcAeczY+OEco6NVMyCuzeu65n7OKPRXOqTUwLmGXO4THbDGElzuwrhD10kZwXgH854HnHnlgZHX8q1N5PFdja0KVx1Ku6bMc6m+o4J3yZuXaNhkBb6zBtcXsLGvXEAEmF4WALTulPnIJxIRkEXGxr8YQEDvv4/GpUjgCoL4O4znzMM/Ccrb4gJN9UzXJhSG1L5sisSU0XdolYfNrRAYZQoaEShcYJY8PFmC8mYavY7J04spD8c+omOIrJ4BTNV3ziYBkehmMf+fGyKnTGErLukO5hvWTHlXNfc7Cf8ZCTbMJ74N6IJAD2ADa4THCzAwhHcdPj+cA+WVOHYvweh50PZ8EpCzujgrGXtk+Mj7OVFeiUcFzxxOL6w6pEyFVgPppa2uvPXw4kHgnpqhUUFguOzDSHlLQDgsBY+oswCaed/wt6GlF2nZlBFsCCdze65JMVi7Tpi2sDafKSoERs4ZYYvHLDueypuK+pHlu4vSDaEljfSo7knKso0llkV9nzHpps/DIGr87hiK4dDDu6qivIMKwLBS3u+A0OIDxqTHTDAQiF8NYJx7erIEIVmtiCh4sdRJ2rvNrCUHjmDcpg78dgAYdTeF4szTkFX6SkComXnJWKNLLzZkFjD+SGYPFFlgGJ5rV1lDpMXpAHNhirFsJ7zjdTSU8jVKSlMqMPDwcJcRGfOgvP0KANFR3lwLCH2gxwQFjXVAb59s0VsrWMCfKMAYEhhDCe+qkPIWNQEys/9Uo2gPjIp5dI9xrNCkz+/RQh+pK/8E4z8Yb2De157KLGo8/IJhvJwygAvQeQWALHsDUjIvUBhD92mifgBjA2faI5Zgvt+S2cPAgupJ4eHJnPzfVhCXrEaGlYnVQHp9c0/4VUvn10Cl1lXMq/q3idMq0NBsacdEexNDtGCjtA3jZ/h1g2pMVZ7EKeoccS3UderVd05ZBnCQHp/QY9qnyY9n5Wi0Wwn/fz1cQjdPwunpkWPxflWR8Yspxxqo9G54hB4a/9HUuRRS2Nf47GOKUrqAk8/h7ccbK40AILCf+AvGn5YXE6JIAkLdNp5DrdEtjAKkr5cRiBoBISAQhId0DoVp6S2A8D6arUZApoD4F1MS5flRNFfNgNAbfJie/onRcAOkqv8LjBIlSpQoUaJEiRJlvvJNgAEAqG9GVu+GoEcAAAAASUVORK5CYII="
      alt="GLPI" width="100" height="55" /></td>
   <td class="title">
    <h2><strong>##ticket.action##</strong>: ##ticket.title##</h2>
    <h4>##lang.ticket.status##: ##ticket.status## ##IFticket.storestatus=4##⏸##ENDIFticket.storestatus##</h4>
    <strong>##lang.ticket.url##</strong>: <a href="##ticket.url##">##ticket.url##</a>
   </td>
  </tr>
 </tbody>
</table>
<p>If you wish to add further information, click on the previous links, or reply directly to this e-mail.</p>
<p>##FOREACH LAST 5 timelineitems##</p>
<div class="timeline ##timelineitems.type##">
 <p class="attributes"><strong>##timelineitems.author##</strong> - ##timelineitems.date##</p>
 <p>##timelineitems.description##</p>
</div>
<p>##ENDFOREACHtimelineitems##</p>
<h4>##lang.ticket.description##:</h4>
<div class="request">
 <p class="attributes"><strong>##ticket.authors##</strong> - ##ticket.creationdate##</p>
 <p>##ticket.description##</p>
</div>
```

### Código en el campo "CSS"

```css
.header {
   width: 100%;
   background-color: #2f3f64;
   color: #eeeeee;
   border: none;
}
.title {
   padding: 10px;
}
.title a {
   color: #dddddd;
}
.attributes {
   background-color: #1111;
   border-radius: 4px;
   padding: 0 5px;
}
.timeline, .request {
   padding: 5px;
   border: thin solid;
   border-radius: 4px;
}
.timeline {
   margin: 5px 15px;
   display: inline-block;
}
.ITILFollowup {
   background-color: #ececec;
   border-color: #cccccc;
}
.TicketTask {
   background-color: #ffe8b9;
   border-color: #e5c88c;
}
.ITILSolution {
   background-color: #9fd6ed;
   border-color: #90c2d8;
}
.request {
   background-color: #e2f2e3;
   border-color: #87aa8a;
}
```


---