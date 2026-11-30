> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assets/tabs/network_name.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Nombre de red

Un nombre de red es la identificación única de una máquina desde el punto de vista de Internet.

![general view of network name](https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/6i2dIWS9a3d2fVjCTdmz/network_name.png)

Generalmente, un dispositivo se identifica mediante uno o más nombres particulares en la red. El servidor DNS resolverá este nombre en una dirección IP. En caso de que se utilicen tanto IPv4 como IPv6, este nombre devolverá dos direcciones IP: una en IPv4 y la otra en IPv6. Es por esto que un nombre de red puede tener varias direcciones IP.

Un nombre de red se compone de un nombre que corresponde a la etiqueta `FQDN` y una o más direcciones IP.

El campo de red IP aparece para recuperar información sobre las diferentes redes IP disponibles. Esta información no se guarda en el nombre de red porque puede tener varias direcciones IP y cada una puede pertenecer a varias redes IP.

!!! info
    Al ingresar un nombre de red, se verifica tanto la validez del nombre como la de cada dirección IP. Si alguno de estos elementos no es válido, se rechaza.

Para agregar una dirección IP a un nombre de red, haga clic en el **+ Agregar** frente a los campos de entrada de dirección IP. Para eliminar una dirección IP, simplemente borre el contenido del campo IP que desea eliminar.

## Alias de red

Muestra una lista de alias para esta red y permite agregar nuevos.

Tradicionalmente, el nombre de red es el utilizado por el DNS para la resolución inversa de una dirección IP, mientras que los alias corresponden al nombre `FQDN` de `CNAME`.

De manera similar, el nombre del alias debe tener una etiqueta `FQDN` válida.


---