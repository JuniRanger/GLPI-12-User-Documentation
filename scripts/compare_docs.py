#!/usr/bin/env python3
"""Compare raw_md/ and docs/ for missing, short, or duplicate Markdown pages."""

from collections import defaultdict
from pathlib import Path
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw_md"
DOCS = ROOT / "docs"
SHORT_RATIO = 0.50
MIN_SOURCE_WORDS = 50


def markdown_words(text: str) -> int:
    first_line = text.splitlines()[:1]
    if first_line and ("complete documentation index" in first_line[0].lower()
                       or "índice completo de la documentación" in first_line[0].lower()):
        text = "\n".join(text.splitlines()[1:])
    text = re.sub(r"(?s)```.*?```|~~~.*?~~~", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"<[^>]+>|`[^`]*`", " ", text)
    return len(re.findall(r"[\wÀ-ÿ]+", text, flags=re.UNICODE))


def load_files(root: Path) -> dict[str, str]:
    return {
        path.relative_to(root).as_posix(): path.read_text(encoding="utf-8", errors="replace")
        for path in root.rglob("*.md")
    }


def duplicate_groups(files: dict[str, str]) -> list[list[str]]:
    groups = defaultdict(list)
    for name, text in files.items():
        normalized = " ".join(text.split())
        if normalized:
            groups[hashlib.sha256(normalized.encode("utf-8")).hexdigest()].append(name)
    return [sorted(paths) for paths in groups.values() if len(paths) > 1]


raw_files = load_files(RAW)
doc_files = load_files(DOCS)
missing = sorted(raw_files.keys() - doc_files.keys())
extra = sorted(doc_files.keys() - raw_files.keys())
short = []
for name in sorted(raw_files.keys() & doc_files.keys()):
    source_words = markdown_words(raw_files[name])
    translated_words = markdown_words(doc_files[name])
    if source_words >= MIN_SOURCE_WORDS and translated_words / source_words < SHORT_RATIO:
        short.append((name, source_words, translated_words, translated_words / source_words))

doc_duplicates = duplicate_groups(doc_files)
raw_duplicates = duplicate_groups(raw_files)

print(f"Archivos Markdown: raw_md={len(raw_files)}, docs={len(doc_files)}")
print(f"Sin traducción: {len(missing)}")
for name in missing:
    print(f"  {name}")
print(f"Solo en docs: {len(extra)}")
for name in extra:
    note = " (posible portada)" if name == "index.md" else ""
    print(f"  {name}{note}")
print(f"Posiblemente cortos (<{SHORT_RATIO:.0%} de palabras, fuente >= {MIN_SOURCE_WORDS}): {len(short)}")
for name, source, translated, ratio in short:
    print(f"  {name}: {translated}/{source} palabras ({ratio:.0%})")
print(f"Grupos duplicados exactos en docs: {len(doc_duplicates)}")
for group in doc_duplicates:
    print("  " + " = ".join(group))
print(f"Grupos duplicados exactos en raw_md: {len(raw_duplicates)}")
for group in raw_duplicates:
    print("  " + " = ".join(group))
