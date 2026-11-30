# Documentación de GLPI 12 en español

Proyecto para descargar la documentación de GLPI 12 desde el índice público de GitBook, traducirla con un endpoint compatible con la API de OpenAI y publicarla con MkDocs Material.

## Requisitos

- Python 3.11 o posterior
- [uv](https://docs.astral.sh/uv/)
- Clave para un servicio compatible con la API de OpenAI para traducir

## Preparar el entorno

```sh
uv sync
cp .env.example .env
```

Configura `OPENAI_API_KEY`, opcionalmente `OPENAI_BASE_URL`, y el modelo compatible en `OPENAI_MODEL` dentro de `.env`.

## Descargar y traducir

Prueba primero con tres páginas:

```sh
uv run python scripts/fetch_docs.py --limit 3
uv run python scripts/translate_docs.py --limit 3
```

Luego ejecuta el lote completo:

```sh
uv run python scripts/fetch_docs.py
uv run python scripts/translate_docs.py
```

La descarga respeta la jerarquía de `/glpi-12/`, elimina el bloque interno `Agent Instructions`, guarda resultados y errores en `raw_md/manifest.json` y conserva las imágenes como URLs absolutas. El manifiesto y las páginas descargadas no se versionan. La traducción puede reanudarse: omite archivos destino no vacíos. Usa `--force` para retraducirlos y `--limit N` para limitar una prueba. Los límites de velocidad de la API se reintentan con backoff exponencial.

## Compilar y ver el sitio

```sh
uv run mkdocs build
uv run mkdocs serve
```

MkDocs genera la navegación desde la jerarquía de `docs/`. La búsqueda integrada y los modos claro/oscuro están habilitados.

## Atribución y licencia

El contenido original pertenece a GLPI / Teclib' y se obtiene de [help.glpi-project.org](https://help.glpi-project.org/). La documentación GLPI 12 declara la licencia [Creative Commons Attribution-ShareAlike 3.0 France (CC BY-SA 3.0 FR)](https://creativecommons.org/licenses/by-sa/3.0/fr/deed.es). Esta traducción y adaptación de formato se distribuye bajo la misma licencia; no es una publicación oficial. La atribución, el enlace a la licencia y la indicación de cambios aparecen también en el sitio.
