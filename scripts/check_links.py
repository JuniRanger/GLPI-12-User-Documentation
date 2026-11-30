#!/usr/bin/env python3
"""Audit Markdown links; --fix repairs only paths confirmed by raw_md sources."""

import argparse
from pathlib import Path
import posixpath
import re
import sys
from collections import defaultdict
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
RAW = ROOT / "raw_md"
LINK = re.compile(r"(?<!!)\[([^\]]*)\]\(\s*(?:<([^>]+)>|([^\s)]+))")
URL = re.compile(r"https?://[^\s)\]>]+")
OFFICIAL = re.compile(r"https?://help\.glpi-project\.org/glpi-12/([^\s)\]>]+)")

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--fix", action="store_true", help="repair confirmed broken local paths")
args = parser.parse_args()

fixed = 0
if args.fix:
    for file in sorted(DOCS.rglob("*.md")):
        source = RAW / file.relative_to(DOCS)
        if not source.is_file():
            continue
        source_targets = {
            unquote(url.split("#", 1)[0].split("?", 1)[0])
            for url in OFFICIAL.findall(source.read_text(encoding="utf-8", errors="replace"))
        }
        text = file.read_text(encoding="utf-8", errors="replace")
        replacements = []
        parent = file.parent.relative_to(DOCS).as_posix()
        for match in LINK.finditer(text):
            group = 2 if match.group(2) is not None else 3
            target = match.group(group) or ""
            parsed = urlsplit(target)
            if parsed.scheme or not parsed.path:
                continue
            if (file.parent / unquote(parsed.path)).is_file():
                continue
            source_path = unquote(parsed.path)
            while source_path.startswith("../"):
                source_path = source_path[3:]
            if source_path not in source_targets or not (DOCS / source_path).is_file():
                continue
            local = posixpath.relpath(source_path, parent)
            suffix = ("?" + parsed.query if parsed.query else "") + ("#" + parsed.fragment if parsed.fragment else "")
            start, end = match.span(group)
            replacements.append((start, end, local + suffix))
        for start, end, value in reversed(replacements):
            text = text[:start] + value + text[end:]
        if replacements:
            file.write_text(text, encoding="utf-8")
            fixed += len(replacements)

issues = []
checked = 0
for file in sorted(DOCS.rglob("*.md")):
    text = file.read_text(encoding="utf-8", errors="replace")
    destinations = []
    for match in LINK.finditer(text):
        label = match.group(1).strip()
        target = match.group(2) or match.group(3) or ""
        destinations.append((match.start(), match.end()))
        line = text.count("\n", 0, match.start()) + 1
        checked += 1
        if not label:
            issues.append((file, line, "enlace con etiqueta vacía", target))
        parsed = urlsplit(target)
        if parsed.scheme or not parsed.path:
            continue
        path = unquote(parsed.path)
        resolved = file.parent / path
        candidates = [resolved]
        if not resolved.suffix:
            candidates.extend([resolved.with_suffix(".md"), resolved / "index.md"])
        if not any(candidate.is_file() for candidate in candidates):
            issues.append((file, line, "destino local inexistente", target))
    for match in URL.finditer(text):
        if "help.glpi-project.org/glpi-12/" not in match.group(0):
            continue
        if any(start <= match.start() < end for start, end in destinations):
            continue
        line = text.count("\n", 0, match.start()) + 1
        issues.append((file, line, "URL de página GLPI fuera de un enlace", match.group(0)))

if args.fix:
    print(f"Reparados {fixed} destinos confirmados contra raw_md.")
if not issues:
    print(f"OK: {checked} enlaces Markdown revisados; no se encontraron problemas.")
    sys.exit(0)

grouped = defaultdict(list)
for issue in issues:
    grouped[issue[2]].append(issue)
for kind, matches in grouped.items():
    print(f"\n{kind}: {len(matches)}")
    for file, line, _, target in matches[:8]:
        print(f"  {file.relative_to(ROOT)}:{line}: {target}")
    if len(matches) > 8:
        print(f"  ... y {len(matches) - 8} más")
print(f"\n{len(issues)} problema(s); {checked} enlaces Markdown revisados.")
sys.exit(1)
