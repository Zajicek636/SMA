"""Convert a simple Markdown file to an A4 PDF with headless Edge/Chrome/Chromium.

Supports what exam answers use: headings, paragraphs, bold, italics, inline
code, links, bullet/numbered lists and pipe tables. Standard library only.

Usage: python build_pdf.py input.md output.pdf --lang en|cs
"""
import argparse
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CSS = """
@page { size: A4; margin: 16mm 14mm; }
body { font-family: "Segoe UI", "DejaVu Sans", Arial, sans-serif; font-size: 10pt; line-height: 1.4; color: #111; }
h1 { font-size: 17pt; margin: 0 0 8pt; }
h2 { font-size: 13pt; margin: 14pt 0 4pt; border-bottom: 1px solid #999; }
h3 { font-size: 11pt; margin: 10pt 0 4pt; }
h1, h2, h3, h2 + p { break-after: avoid; }
p { margin: 4pt 0 6pt; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 8.5pt; }
th, td { border: 1px solid #999; padding: 3pt 4pt; vertical-align: top; overflow-wrap: break-word; }
th { background: #eee; text-align: left; }
.num { text-align: right; white-space: nowrap; }
tr { break-inside: avoid; }
thead { display: table-header-group; }
"""

BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]
BROWSER_COMMANDS = ["google-chrome", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge"]


def inline(text):
    text = html.escape(text.replace(r"\|", "|"), quote=False)
    text = re.sub(r"(\d) %", "\\1\u00a0%", text)
    text = re.sub(r"&lt;br\s*/?&gt;", "<br>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)


def cells(line):
    line = line.strip()
    line = line[1:] if line.startswith("|") else line
    line = line[:-1] if line.endswith("|") and not line.endswith(r"\|") else line
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)]


def table_row(row, numeric):
    # A wide row with only a label and one text (e.g. Interpretation) spans the table.
    if len(row) > 3 and row[0] and sum(map(bool, row)) == 2:
        text = next(c for c in row[1:] if c)
        return f'<tr><td>{inline(row[0])}</td><td colspan="{len(row) - 1}">{inline(text)}</td></tr>'
    return "<tr>" + "".join(
        f'<td class="num">{inline(c)}</td>' if n else f"<td>{inline(c)}</td>" for c, n in zip(row, numeric)
    ) + "</tr>"


def to_html(markdown):
    lines, out, i = markdown.splitlines(), [], 0
    separator = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")
    special = re.compile(r"^\s*(#{1,6}\s|[-*]\s|\d+\.\s|\|)")
    while i < len(lines):
        line = lines[i]
        heading = re.match(r"^(#{1,6})\s+(.*)", line)
        if not line.strip() or re.match(r"^\s*-{3,}\s*$", line):
            i += 1
        elif heading:
            level = len(heading[1])
            out.append(f"<h{level}>{inline(heading[2])}</h{level}>")
            i += 1
        elif line.lstrip().startswith("|") and i + 1 < len(lines) and separator.match(lines[i + 1]):
            head = cells(line)
            numeric = [c.endswith(":") and not c.startswith(":") for c in cells(lines[i + 1])]
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>")
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                row = cells(lines[i])
                if len(row) != len(head):
                    sys.exit(f"Table row has {len(row)} cells, header has {len(head)}: {lines[i]}")
                out.append(table_row(row, numeric))
                i += 1
            out.append("</tbody></table>")
        elif re.match(r"^\s*([-*]|\d+\.)\s+", line):
            tag = "ol" if re.match(r"^\s*\d", line) else "ul"
            out.append(f"<{tag}>")
            while i < len(lines) and (item := re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)", lines[i])):
                out.append(f"<li>{inline(item[1])}</li>")
                i += 1
            out.append(f"</{tag}>")
        else:
            paragraph = [line.strip()]
            i += 1
            while i < len(lines) and lines[i].strip() and not special.match(lines[i]):
                paragraph.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
    return "\n".join(out)


def find_browser():
    for path in BROWSERS:
        if os.path.exists(path):
            return path
    return next((found for name in BROWSER_COMMANDS if (found := shutil.which(name))), None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--lang", default="en", choices=["en", "cs"])
    args = parser.parse_args()

    browser = find_browser()
    if not browser:
        sys.exit("No Edge, Chrome or Chromium found; use another PDF tool.")
    body = to_html(args.source.read_text(encoding="utf-8-sig"))
    page = (
        f'<!DOCTYPE html><html lang="{args.lang}"><head><meta charset="utf-8">'
        f"<title>{html.escape(args.target.stem)}</title><style>{CSS}</style></head><body>{body}</body></html>"
    )
    target = args.target.resolve()
    target.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        source = Path(tmp, "page.html")
        source.write_text(page, encoding="utf-8")
        result = subprocess.run(
            [browser, "--headless", "--disable-gpu", "--no-pdf-header-footer",
             f"--user-data-dir={Path(tmp, 'profile')}", f"--print-to-pdf={target}", source.as_uri()],
            capture_output=True, text=True, errors="replace", timeout=90,
        )
    if not target.exists() or target.stat().st_size == 0:
        sys.exit(f"PDF was not created.\n{result.stderr[-800:]}")
    print(f"Created {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
