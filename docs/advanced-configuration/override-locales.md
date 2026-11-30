> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/advanced-configuration/override-locales.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Sobrescribir las configuraciones regionales de GLPI

GLPI utiliza la herramienta [gettext](https://www.gnu.org/software/gettext/) para administrar sus traducciones. Puede sobrescribir la configuración predeterminada. Este es el método preferido en lugar de editar los archivos .po originales y correr el riesgo de perder sus cambios al actualizar GLPI.

Para hacerlo, debe crear un archivo llamado `filename.po` en el directorio `files/_locales/core/`. También puede crear sobrescripciones para plugins con el mismo método en el directorio `files/_locales/pluginkey/`, donde `pluginkey` coincide con el nombre de la carpeta del plugin.

!!! info
    Dependiendo de su configuración de GLPI, el directorio `_locales` puede ubicarse en otra parte (si proporcionó un archivo `local_define.php` con una constante `GLPI_LOCAL_I18N_DIR`). Es posible tener varios archivos, para administrar varios idiomas, por ejemplo.

El archivo debe ser un archivo `gettext` válido. Puede utilizar [Poedit](https://poedit.net/) para crearlo.

```po
# Override PO file
#
msgid ""
msgstr ""
"Project-Id-Version: PACKAGE VERSION\n"
"Report-Msgid-Bugs-To: \n"
"POT-Creation-Date: 2019-04-13 10:43+0200\n"
"PO-Revision-Date: 2019-04-13 10:43+0200\n"
"Last-Translator: Automatically generated\n"
"Language-Team: none\n"
"Language: en_GB\n"
"MIME-Version: 1.0\n"
"Content-Type: text/plain; charset=UTF-8\n"
"Content-Transfer-Encoding: 8bit\n"
"Plural-Forms: nplurals=2; plural=(n != 1);\n"

msgid "Login"
msgstr "Login from local gettext"
```

`msgid` es la cadena de origen, `msgstr` es la traducción. Puede encontrar las oraciones de origen correctas para usar en el archivo `locales/glpi.pot`.

A continuación, debe compilar su archivo .po en un archivo .mo que GLPI pueda leer. Para hacerlo, puede usar el siguiente comando:

```
$ cd files/_locales/core/
$ msgfmt -o filename.mo filename.po
```

Finalmente, GLPI utiliza un sistema de caché para evitar cargar los archivos MO en cada petición. Necesitas limpiar la caché para ver tus cambios. Para hacerlo, en el modo de depuración, ve a "Configuración > General", pestaña "Rendimiento" y haz clic en el botón "Restablecer" en la sección "Caché de traducción". Si tienes acceso a la línea de comandos, también puedes limpiar esta caché usando el comando CLI `glpi:cache:clear`. Si limpias la caché con el comando CLI, asegúrate de ejecutar el comando como el usuario del servidor web.