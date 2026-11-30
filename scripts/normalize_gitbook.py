#!/usr/bin/env python3
"""Convert GitBook-only blocks in docs/ to Markdown/MkDocs-friendly content."""

from pathlib import Path
import re
import textwrap

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
TAG = re.compile(r"\{%[^}]+%\}")
FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})")
HINT = re.compile(
    r"\{%[ \t]*hint[ \t]+style=([\"'])(?P<style>[^\"']+)\1[^%]*%\}(?P<body>.*?)\{%[ \t]*endhint[ \t]*%\}",
    re.S,
)
ARCADE = re.compile(r'\{%\s*@arcade/embed\s+url="<(https?://[^>]+)>"[^%]*%\}')
CONTENT_REF = re.compile(
    r'(?ms)^[ \t]*\{%\s*content-ref\s+url="[^"]+"\s*%\}[ \t]*\n'
    r'(?P<link>.*?)^[ \t]*\{%\s*endcontent-ref\s*%\}[ \t]*'
)
STEPPER = re.compile(
    r"(?ms)^(?P<indent>[ \t]*)\{%\s*stepper\s*%\}(?P<title>[^\n]*)\n"
    r"(?P<body>.*?)^[ \t]*\{%\s*endstepper\s*%\}[ \t]*"
)
STEP = re.compile(
    r"(?ms)^[ \t]*\{%\s*step\s*%\}[ \t]*\n(?P<body>.*?)^[ \t]*\{%\s*endstep\s*%\}[ \t]*"
)
COLUMN = re.compile(r"(?P<tag>\{%\s*(?:columns|endcolumns|column(?:\s+[^%]+)?|endcolumn)\s*%\})(?P<tail>[^\n]*)")
HINT_TYPES = {"success": "tip", "info": "info", "warning": "warning", "danger": "danger", "important": "warning"}


def _convert_segment(text: str) -> str:
    text = ARCADE.sub(lambda m: f"[Abrir demostración interactiva]({m.group(1)})", text)
    text = CONTENT_REF.sub(lambda m: "- " + m.group("link").strip(), text)

    def hint(match: re.Match[str]) -> str:
        line_start = text.rfind("\n", 0, match.start()) + 1
        prefix = text[line_start:match.start()]
        line_end = text.find("\n", match.end())
        suffix = text[match.end():line_end if line_end >= 0 else len(text)]
        body = match.group("body")
        if prefix.strip() or suffix.strip():
            return body
        kind = HINT_TYPES.get(match.group("style").lower(), "note")
        body = textwrap.dedent(body).strip("\n")
        if not body.strip():
            return ""
        indent = prefix
        content = "\n".join(indent + "    " + line if line else "" for line in body.splitlines())
        return f"{indent}!!! {kind}\n{content}"

    text = HINT.sub(hint, text)

    def stepper(match: re.Match[str]) -> str:
        indent = match.group("indent")
        title = match.group("title").strip()
        body = match.group("body")
        output = [f"{indent}### {title}"] if title else []
        cursor = 0
        number = 0
        for step in STEP.finditer(body):
            output.append(body[cursor:step.start()].rstrip())
            content = textwrap.dedent(step.group("body")).strip("\n")
            if content:
                lines = content.splitlines()
                first = next((i for i, line in enumerate(lines) if line.strip()), None)
                if first is not None:
                    number += 1
                    leading = lines[first].strip()
                    if leading.startswith("#"):
                        leading = re.sub(r"^#{1,6}\s*", "", leading).strip()
                        if not (leading.startswith("**") and leading.endswith("**")):
                            leading = f"**{leading}**"
                    tail = lines[first + 1:]
                    if leading.startswith(("- ", "* ", "+ ")) or re.match(r"\d+[.)]\s", leading):
                        rendered = [f"{indent}{number}."]
                        rendered.extend(indent + "   " + line if line else "" for line in lines[first:])
                    else:
                        rendered = [f"{indent}{number}. {leading}"]
                        rendered.extend(indent + "   " + line if line else "" for line in tail)
                    output.extend(rendered)
            cursor = step.end()
        output.append(body[cursor:].rstrip())
        return "\n".join(part for part in output if part != "")

    text = STEPPER.sub(stepper, text)

    def column(match: re.Match[str]) -> str:
        tag = match.group("tag")
        tail = match.group("tail").strip()
        kind_match = re.search(r"columns|endcolumns|column|endcolumn", tag)
        kind = kind_match.group(0) if kind_match else "column"
        if kind == "columns" and tail:
            line_start = text.rfind("\n", 0, match.start()) + 1
            if not text[line_start:match.start()].strip() and not re.search(r"(?m)^#{1,6}\s+\S", text):
                return f"# {tail}\n\n"
            return f"\n\n{tail}\n\n"
        return "\n\n"


    text = COLUMN.sub(column, text)
    return TAG.sub("", text)


def normalize_gitbook_text(text: str) -> str:
    """Normalize GitBook blocks outside fenced code examples."""
    result = []
    segment = []
    fence_char = None
    fence_len = 0
    for line in text.splitlines(keepends=True):
        match = FENCE.match(line)
        if fence_char is None and match:
            result.append(_convert_segment("".join(segment)))
            segment.clear()
            fence_char, fence_len = match.group(1)[0], len(match.group(1))
            result.append(line)
        elif fence_char is not None:
            result.append(line)
            if match and match.group(1)[0] == fence_char and len(match.group(1)) >= fence_len:
                fence_char = None
                fence_len = 0
        else:
            segment.append(line)
    result.append(_convert_segment("".join(segment)))
    return "".join(result)


def main() -> None:
    changed_files = converted_tags = remaining = 0
    for path in sorted(DOCS.rglob("*.md")):
        before = path.read_text(encoding="utf-8", errors="replace")
        after = normalize_gitbook_text(before)
        if after != before:
            path.write_text(after, encoding="utf-8")
            changed_files += 1
        converted_tags += len(TAG.findall(before)) - len(TAG.findall(after))
        remaining += len(TAG.findall(after))
    print(f"Normalizados {converted_tags} marcadores en {changed_files} páginas; {remaining} permanecen (posiblemente dentro de ejemplos de código).")


if __name__ == "__main__":
    main()
