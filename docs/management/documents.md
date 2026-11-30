> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/documents.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Documentos

La gestión de documentos en GLPI permite almacenar documentos digitales o enlaces web ordenados bajo diferentes encabezados.

Un documento se describe mediante un **nombre** y un **comentario** y se puede asociar a un **encabezado**.

El archivo correspondiente al documento se puede agregar de varias maneras:

* Desde el disco local;
* Utilizando un enlace web que apunte a un documento (imagen, página HTML, PDF...);
* Utilizando un archivo transferido previamente por FTP a la subcarpeta */files/\_uploads/* de la instalación de GLPI.

También se puede proporcionar un tipo MIME.

!!! info
    \* Los tipos de documentos autorizados en GLPI según su extensión se definen en **Configuración** > **下拉菜单** > **Gestión** > **Tipos de documentos** Para ver los diferentes tipos de archivos que se pueden descargar, vaya a [esta sección](https://github.com/glpi-network/gitbook/blob/develop/manual/modules/management/documents.html#downloadable-file-types) \* Los encabezados de documentos pueden ser jerárquicos \* La opción **En la lista negra para importación** permite excluir este documento de la importación por parte de los recolectores; es útil para imágenes de firmas, logotipos...

![A GLPI document](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Wzv2deNMSQ1SAXDg8yZR/documents.png)

***

## Elementos <a href="#elements" id="elements"></a>

Esta pestaña muestra los elementos de GLPI vinculados a este presupuesto, así como su valor.

<a href="https://help.glpi-project.org/glpi-12/tabs/item.md" class="button secondary">Ir a Elementos</a>

***

## Documentos

La pestaña de documentos le permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento ya cargado en GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Notas

La nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del Cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor antiguo y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para los desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un elemento, toda la información se muestra en una sola página desde la pestaña *All*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.

## Tipos de archivos descargables

<table><thead><tr><th width="391">NOMBRE</th><th width="144">EXTENSIÓN</th><th>CARGA AUTORIZADA POR DEFECTO</th></tr></thead><tbody><tr><td>Adobe Illustrator</td><td>ai</td><td>Sí</td></tr><tr><td>AIFF</td><td>aiff</td><td>Sí</td></tr><tr><td>BMP</td><td>bmp</td><td>Sí</td></tr><tr><td>BZip</td><td>bz2</td><td>Sí</td></tr><tr><td>Cabecera C</td><td>h</td><td>Sí</td></tr><tr><td>Código fuente C</td><td>c</td><td>Sí</td></tr><tr><td>Valores separados por comas</td><td>csv</td><td>Sí</td></tr><tr><td>Debian</td><td>deb</td><td>Sí</td></tr><tr><td>DjVu</td><td>djvu</td><td>Sí</td></tr><tr><td>DVI</td><td>dvi</td><td>Sí</td></tr><tr><td>Excel</td><td>xls</td><td>Sí</td></tr><tr><td>Excel</td><td>XML/xlsx</td><td>Sí</td></tr><tr><td>Flash</td><td>swf</td><td>Sí</td></tr><tr><td>GIF</td><td>gif</td><td>Sí</td></tr><tr><td>GIMP multicapa</td><td>xcf</td><td>Sí</td></tr><tr><td>GZ</td><td>gz</td><td>Sí</td></tr><tr><td>HTML</td><td>html</td><td>Sí</td></tr><tr><td>JPEG</td><td>jpg</td><td>Sí</td></tr><tr><td>JPEG</td><td>jpeg</td><td>Sí</td></tr><tr><td>Archivo JSON</td><td>json</td><td>Sí</td></tr><tr><td>LaTeX</td><td>tex</td><td>Sí</td></tr><tr><td>Midi</td><td>mid</td><td>Sí</td></tr><tr><td>MNG</td><td>mng</td><td>Sí</td></tr><tr><td>MP3</td><td>mp3</td><td>Sí</td></tr><tr><td>MPEG</td><td>mpg</td><td>Sí</td></tr><tr><td>Oasis Open Office Base</td><td>odb</td><td>Sí</td></tr><tr><td>Oasis Open Office Calc</td><td>ods</td><td>Sí</td></tr><tr><td>Oasis Open Office Calc Template</td><td>ots</td><td>Sí</td></tr><tr><td>Oasis Open Office Chart</td><td>odc</td><td>Sí</td></tr><tr><td>Oasis Open Office Draw</td><td>odg</td><td>Sí</td></tr><tr><td>Oasis Open Office Draw Template</td><td>otg</td><td>Sí</td></tr><tr><td>Oasis Open Office HTML</td><td>oth</td><td>Sí</td></tr><tr><td>Oasis Open Office Image</td><td>odi</td><td>Sí</td></tr><tr><td>Oasis Open Office Impress</td><td>odp</td><td>Sí</td></tr><tr><td>Oasis Open Office Impress Template</td><td>otp</td><td>Sí</td></tr><tr><td>Oasis Open Office Math</td><td>odf</td><td>Sí</td></tr><tr><td>Oasis Open Office Writer</td><td>odt</td><td>Sí</td></tr><tr><td>Oasis Open Office Writer Master</td><td>odm</td><td>Sí</td></tr><tr><td>Oasis Open Office Writer Template</td><td>ott</td><td>Sí</td></tr><tr><td>Ogg Vorbis</td><td>ogg</td><td>Sí</td></tr><tr><td>OpenOffice</td><td>sxw</td><td>Sí</td></tr><tr><td>OpenOffice Calc</td><td>sxc</td><td>Sí</td></tr><tr><td>OpenOffice Impress</td><td>sxi</td><td>Sí</td></tr><tr><td>Pascal</td><td>pas</td><td>Sí</td></tr><tr><td>PDF</td><td>pdf</td><td>Sí</td></tr><tr><td>Photoshop</td><td>psd</td><td>Sí</td></tr><tr><td>PNG</td><td>png</td><td>Sí</td></tr><tr><td>PostScript</td><td>eps</td><td>Sí</td></tr><tr><td>PostScript</td><td>ps</td><td>Sí</td></tr><tr><td>PowerPoint</td><td>ppt</td><td>Sí</td></tr><tr><td>PowerPoint</td><td>XML/pptx</td><td>Sí</td></tr><tr><td>QuickTime</td><td>mov</td><td>Sí</td></tr><tr><td>QuickTime</td><td>question</td><td>Sí</td></tr><tr><td>RealAudio</td><td>ra</td><td>Sí</td></tr><tr><td>RealAudio</td><td>ram</td><td>Sí</td></tr><tr><td>RealAudio</td><td>rm</td><td>Sí</td></tr><tr><td>RedHat/Mandrake/SuSE</td><td>rpm</td><td>Sí</td></tr><tr><td>RTF</td><td>rtf</td><td>Sí</td></tr><tr><td>Scalable Vector Graphics</td><td>svg</td><td>Sí</td></tr><tr><td>StarOffice</td><td>sdd</td><td>Sí</td></tr><tr><td>StarOffice</td><td>sdw</td><td>Sí</td></tr><tr><td>Stuffit</td><td>sit</td><td>Sí</td></tr><tr><td>texte</td><td>txt</td><td>Sí</td></tr><tr><td>TGZ</td><td>tgz</td><td>Sí</td></tr><tr><td>TIFF</td><td>tif</td><td>Sí</td></tr><tr><td>WAV</td><td>wav</td><td>Sí</td></tr><tr><td>Windows Media</td><td>asf</td><td>Sí</td></tr><tr><td>Windows Media</td><td>avi</td><td>Sí</td></tr><tr><td>Windows Media</td><td>wmv</td><td>Sí</td></tr><tr><td>Word</td><td>doc</td><td>Sí</td></tr><tr><td>Word</td><td>XML/docx</td><td>Sí</td></tr><tr><td>xml</td><td>xml</td><td>Sí</td></tr><tr><td>zip</td><td>zip</td><td>Sí</td></tr></tbody></table>


---