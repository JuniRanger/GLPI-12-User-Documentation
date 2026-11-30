> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/management/contacts.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Contactos

Los usuarios de GLPI son las personas que cuentan con autenticación para la aplicación GLPI. Las personas externas, habitualmente asociadas con contratos, se conocen en GLPI como `Contacts`.

Un contacto se caracteriza por su información de identidad habitual, así como por su cargo, número de teléfono, dirección de correo electrónico... Definir una lista de tipos de contacto permite clasificar los contactos por tipo. También es posible exportar un contacto en formato vCard.

![A contact in GLPI](https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2Fgit-blob-5572d3f5a38efe45c0d03f45a1a08eb2ff7b110b%2Fcontact-en.png?alt=media)

!!! info
    La lista de posibles cargos para un contacto es la misma que la lista de posibles cargos para los usuarios.

***

## Proveedores

La pestaña *Proveedores* se utiliza para mostrar o agregar proveedores vinculados.

<a href="https://help.glpi-project.org/glpi-12/management/suppliers.md" class="button secondary">Ir a Proveedores</a>

***

## Documentos

La pestaña de documentos permite vincular diferentes tipos de archivos a un material (PDF, txt, png, etc.). Puede adjuntar un documento que ya se haya subido a GLPI o agregar uno nuevo directamente desde esta pestaña.

<a href="https://help.glpi-project.org/glpi-12/tabs/documents.md" class="button secondary">Ir a Documentos</a>

***

## Enlaces

Los enlaces ofrecen varias posibilidades. Enviar el archivo de objeto de GLPI a otra URL de su elección, o generar un archivo RDP, por ejemplo.

<a href="https://help.glpi-project.org/glpi-12/assets/tabs/links.md" class="button secondary">Ir a Enlaces</a>

***

## Notas

Nota le permite agregar texto enriquecido y adjuntar un documento.

<a href="broken://pages/XipgLcc0ZI9rHIHkMeM7" class="button secondary">Ir a Notas</a>

***

## Historial

La pestaña *Historial* se utiliza para mostrar cualquier cambio realizado en un elemento. Está disponible la siguiente información sobre los cambios:

* ID del cambio.
* Fecha y hora en que se realizó el cambio.
* Usuario que realizó el cambio. Si este campo no está lleno, significa que la acción se realizó automáticamente (Por ejemplo: actualización automática de inventario).
* Campo que fue modificado.
* Descripción del cambio que se realizó.

La descripción del cambio representa ya sea la diferencia entre el valor anterior y el nuevo (Por ejemplo, con el campo de ubicación: Cambiar Sede a Oficina Remota A), o la explicación de la acción que se llevó a cabo (Por ejemplo: Desinstalación de un software: "Gimp 2.0").

!!! info
    Para listas desplegables u objetos con una relación padre/hijo, la modificación de un hijo aparecerá en el historial del elemento padre.

***

## Toda la información

Para un ítem, toda la información se muestra en una página desde la pestaña *All*. Esto muestra todas las pestañas del formulario de un objeto en una sola vista, una debajo de la otra.


---