[Para ver el índice completo de la documentación, consulte ](llms.txthttps://help.glpi-project.org/llms.txt)[. Las versiones Markdown de las páginas de documentación están disponibles añadiendo ]( a las URL de la página; esta página está disponible como https://help.glpi-project.org/glpi-12/setup/general/management.mdMarkdown)[](. Los agentes también pueden buscar y leer esta documentación a través de https://help.glpi-project.org/~gitbook/mcpServidor MCP)`.md`> .

# Gestión

El único parámetro de configuración disponible en esta página es el límite de tamaño para los documentos que se suben.

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/Dhn7VZ2qYeBY8lTnHakX/max_upload.png" alt=""><figcaption></figcaption></figure>

!!! info
    Si el `upload_max_filesize` La directiva de PHP es inferior a la que se ha establecido aquí, entonces `upload_max_filesize` será el factor limitante. También es posible que necesite asegurarse de que `post_max_size` La directiva está establecida al menos un poco por encima `upload_max_filesize`.


---