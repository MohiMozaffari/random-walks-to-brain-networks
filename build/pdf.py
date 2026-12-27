import base64, html, re, subprocess, tempfile
from pathlib import Path

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

CSS = """
@page { size: A4; margin: 20mm 19mm 18mm; @bottom-center { content: counter(page); font: 8.5pt Inter; color: #777 } }
@page :first { margin: 0; @bottom-center { content: none } }
body { font: 11pt/1.5 'Source Sans 3', sans-serif; color: #1c1c1c; margin: 0 }
h1, h2, h3 { font-family: Inter; line-height: 1.2; break-after: avoid }
h1 { font-size: 22pt; margin: 0 0 4mm } h2 { font-size: 13.5pt; margin: 8mm 0 2mm } h3 { font-size: 11pt; margin: 5mm 0 1mm }
p { margin: 0 0 2.6mm; orphans: 3; widows: 3 } li { margin-bottom: .8mm } ul { margin: 0 0 3mm; padding-left: 5mm }
a { color: #0b5a7a; text-decoration: none }
code { font: 9pt 'DejaVu Sans Mono'; background: #f1f1ee; padding: 0 1mm }
pre { font: 7.9pt/1.42 'DejaVu Sans Mono'; background: #f6f6f3; border-left: 2.5pt solid #c9c9c2; padding: 2.5mm 3mm; margin: 0 0 3mm; white-space: pre-wrap }
.stub pre { background: #fff8e8; border-color: #e0a020 } pre.out { background: none; border-color: #0b5a7a }
.short pre { break-inside: avoid } img.fig { max-width: 100%; max-height: 78mm; display: block; margin: 1mm auto 4mm }
.chapter { break-before: page } .meta { color: #555; font-size: 10pt; margin-bottom: 6mm; border-bottom: .5pt solid #bbb; padding-bottom: 3mm }
.q { break-inside: avoid; margin: 4mm 0 } .lines { height: 21mm; background: repeating-linear-gradient(#fff 0 6.8mm, #ccc 6.8mm 7mm) }
.cap { color: #555; font-size: 9.5pt; margin-bottom: 1mm; break-after: avoid }
.cover { height: 297mm; box-sizing: border-box; padding: 30mm 24mm; background: #14303c; color: #fff; break-after: page; position: relative }
.cover h1 { font-size: 38pt; font-weight: 700; margin: 0 0 8mm } .cover p { font-size: 15pt; max-width: 145mm }
.cover img { width: 100%; margin-top: 12mm } .cover .by { position: absolute; bottom: 24mm; font: 12pt Inter }
table { border-collapse: collapse; width: 100%; margin: 3mm 0 } td, th { text-align: left; padding: 1.7mm 2mm; border-bottom: .5pt solid #ccc; vertical-align: top }
"""


def md(text):
    return markdown.markdown(text, extensions=["tables", "sane_lists"]).replace("<h1", "<h3").replace("</h1", "</h3")


def py(text, cls=""):
    if text.count("\n") < 26:
        cls += " short"
    return f'<div class="{cls}">{highlight(text, PythonLexer(), HtmlFormatter(nowrap=False))}</div>'


def outputs(cell):
    out = ""
    for o in cell.outputs:
        if o.get("text"):
            out += f'<pre class="out">{html.escape(o["text"].rstrip())}</pre>'
        png = o.get("data", {}).get("image/png")
        if png:
            out += f'<img class="fig" src="data:image/png;base64,{png}">'
    return out


def make_pdf(root, repo, chapters, ran):
    pre = (root / "build/preface.md").read_text(encoding="utf-8").replace("REPO", repo)
    cover = base64.b64encode((root / "assets/cover.png").read_bytes()).decode()
    body = [f'<div class="cover"><h1>From Random Walks to Brain Networks</h1><p>A Python workbook for complex systems, '
            f'built from my own projects</p><img src="data:image/png;base64,{cover}"><div class="by">Mohaddeseh Mozaffari</div></div>', md(pre)]
    rows = "".join(f"<tr><td>{m['n']}</td><td><a href='#c{m['n']}'>{m['title']}</a></td><td>{m['concept']}</td><td>{m['level']}</td></tr>" for m, _ in chapters)
    body.append(f"<h2>Chapters</h2><table><tr><th></th><th>Chapter</th><th>Ideas</th><th>Level</th></tr>{rows}</table>")
    answers = ['<div class="chapter"><h1>Answers</h1><p>Try first, look later. Runnable versions are in the <code>solutions</code> folder.</p>']
    for (m, blocks), nb in zip(chapters, ran):
        body.append(f'<div class="chapter" id="c{m["n"]}"><h1>{m["n"]}. {m["title"]}</h1><div class="meta">{m["level"]} · about {m["minutes"]} min · '
                    f'you need: {m["needs"]}<br>Based on <a href="{m["url"]}">{m["origin"]}</a></div>')
        answers.append(f'<h2>{m["n"]}. {m["title"]}</h2>')
        q = 0
        for kind, text in blocks:
            if kind == "md":
                body.append(md(text))
            elif kind == "stub":
                body.append(py(text, "stub"))
            elif kind == "exercise":
                new = text[text.index("def betti1"):] if "def betti1" in text else text
                answers.append(py(new))
            elif kind == "code":
                cell = next(c for c in nb.cells if c.cell_type == "code" and c.source == "ready()\n" + text)
                body.append(py(text) + '<div class="cap">What you should see:</div>' + outputs(cell))
            elif kind == "question":
                q += 1
                body.append(f'<div class="q"><b>Question {q}.</b> {md(text)[3:-4]}<div class="lines"></div></div>')
            elif kind == "answer":
                answers.append(f"<p><b>Question {q}.</b> {md(text)[3:-4]}</p>")
        body.append("</div>")
    page = f"<!doctype html><html lang='en'><meta charset='utf-8'><title>From Random Walks to Brain Networks</title><style>{CSS}{HtmlFormatter(style='friendly').get_style_defs('.highlight')}.highlight{{background:none}}</style>{''.join(body)}{''.join(answers)}</div></html>"
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "book.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={root / 'workbook.pdf'}", str(src)], check=True, capture_output=True)
