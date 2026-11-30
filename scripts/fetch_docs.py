#!/usr/bin/env python3
"""Descarga las páginas Markdown listadas para GLPI 12."""

from __future__ import annotations

import argparse
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

import httpx

ROOT = Path(__file__).resolve().parents[1]
INDEX_URL = "https://help.glpi-project.org/llms.txt"
RAW = ROOT / "raw_md"
MANIFEST = RAW / "manifest.json"
LINK = re.compile(r"\[[^\]]*\]\((https://help\.glpi-project\.org/glpi-12/[^)]+)\)")
IMAGE = re.compile(r"(!\[[^\]]*\]\()([^\s)]+)(\))")
HTML_SRC = re.compile(r"(?i)(\bsrc\s*=\s*)([\"'])([^\"']+)([\"'])")
AGENT_TAIL = re.compile(r"(?im)^#{1,6}\s*Agent Instructions\s*$[\s\S]*\Z")


def page_urls(index: str) -> list[str]:
    """Return only safe, unique GLPI 12 Markdown page URLs from the index."""
    urls = []
    for candidate in LINK.findall(index):
        parsed = urlparse(candidate)
        path = unquote(parsed.path)
        if parsed.netloc != "help.glpi-project.org" or not path.startswith("/glpi-12/"):
            continue
        if ".." in path.split("/") or "\\" in path:
            continue
        if not path.endswith(".md"):
            path = path.rstrip("/") + ".md"
        normalized = parsed._replace(path=path, query="", fragment="").geturl()
        if normalized not in urls:
            urls.append(normalized)
    return urls


def target_path(url: str) -> Path:
    relative = unquote(urlparse(url).path).removeprefix("/glpi-12/")
    return RAW / relative


def absolute_images(text: str, page_url: str) -> str:
    text = IMAGE.sub(lambda m: m.group(1) + urljoin(page_url, m.group(2)) + m.group(3), text)
    return HTML_SRC.sub(lambda m: m.group(1) + m.group(2) + urljoin(page_url, m.group(3)) + m.group(4), text)


def get(client: httpx.Client, url: str, attempts: int = 4) -> str:
    error = None
    for attempt in range(attempts):
        try:
            response = client.get(url)
            response.raise_for_status()
            return response.text
        except httpx.HTTPStatusError as exc:
            error = exc
            if exc.response.status_code not in (408, 425, 429) and exc.response.status_code < 500:
                break
            retry_after = exc.response.headers.get("Retry-After")
            delay = float(retry_after) if retry_after and retry_after.isdigit() else 0.8 * (2**attempt)
        except httpx.HTTPError as exc:
            error = exc
            delay = 0.8 * (2**attempt)
        if attempt + 1 < attempts:
            time.sleep(min(delay, 30))
    raise error  # type: ignore[misc]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, help="Limita páginas para una descarga de prueba")
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    records = []
    with httpx.Client(timeout=30, headers={"User-Agent": "GLPI12-es-docs/0.1"}) as client:
        index = get(client, INDEX_URL)
        urls = page_urls(index)
        if args.limit is not None:
            if args.limit < 1:
                parser.error("--limit debe ser mayor que cero")
            urls = urls[: args.limit]
        for i, url in enumerate(urls):
            path = target_path(url)
            try:
                content = AGENT_TAIL.sub("", get(client, url))
                content = absolute_images(content, url).rstrip() + "\n"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
                record = {"url": url, "file": path.relative_to(RAW).as_posix(), "status": "downloaded"}
            except Exception as exc:  # Record per-page failures and continue the batch.
                record = {"url": url, "file": path.relative_to(RAW).as_posix(), "status": "failed", "error": str(exc)}
            records.append(record)
            print(f"[{i + 1}/{len(urls)}] {record['status']}: {record['file']}")
            if i + 1 < len(urls):
                time.sleep(0.25)
    MANIFEST.write_text(json.dumps({"index": INDEX_URL, "retrieved_at": datetime.now(timezone.utc).isoformat(), "pages": records}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    failed = sum(page["status"] == "failed" for page in records)
    print(f"Manifiesto: {MANIFEST.relative_to(ROOT)} ({len(records) - failed}/{len(records)} descargadas)")
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
