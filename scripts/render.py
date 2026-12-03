#!/usr/bin/env python3

import argparse
import re
import subprocess
from html import escape
from pathlib import Path

HTML_START = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
body {{
    font-family: sans-serif;
    line-height: 1.5;
}}
</style>
</head>
<body>
"""

parser = argparse.ArgumentParser(
    description="Rendert eine Markdown-Datei als HTML."
)

parser.add_argument("input", type=Path, help="Pfad zur Markdown-Datei")
parser.add_argument(
    "-o", "--output", type=Path, help="Ausgabedatei (Standard: Eingabepfad mit .html)"
)

args = parser.parse_args()

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---(?:\n|\Z)", re.DOTALL)


def read_markdown(path):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        return text

    body = text[match.end() :]
    title = re.search(r"^title:[ \t]*(.+?)[ \t]*$", match.group(1), re.MULTILINE)
    if not title:
        return body

    heading = title.group(1).strip("\"'")
    return f"# {heading}\n\n{body}"


output = args.output or args.input.with_suffix(".html")
if output.resolve() == args.input.resolve():
    parser.error("Ein- und Ausgabedatei müssen verschieden sein.")

try:
    result = subprocess.run(
        [
            "pandoc",
            "-f",
            "commonmark",
            "-t",
            "html",
        ],
        input=read_markdown(args.input),
        stdout=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        check=True,
    )

    html = HTML_START.format(title=escape(args.input.stem)) + result.stdout
    output.write_text(html + "</body>\n</html>\n", encoding="utf-8")
except (OSError, UnicodeError, subprocess.CalledProcessError) as error:
    parser.exit(1, f"Fehler beim Rendern: {error}\n")

print(f"HTML erfolgreich erstellt: {output}")
