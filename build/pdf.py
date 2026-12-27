import base64, html, re, subprocess, tempfile
from pathlib import Path

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

FONT_DIR = Path(__file__).resolve().parent / "fonts"
FONTS = "".join(
    f"@font-face {{ font-family: '{name}'; font-weight: {w}; font-style: {style}; src: url('{(FONT_DIR / f'{slug}-latin-{w}-{style}.woff2').as_uri()}') }}\n"
    for name, slug, faces in [("Space Grotesk", "space-grotesk", [(500, "normal"), (700, "normal")]),
                              ("IBM Plex Sans", "ibm-plex-sans", [(400, "normal"), (600, "normal"), (400, "italic")]),
                              ("JetBrains Mono", "jetbrains-mono", [(400, "normal"), (700, "normal")])]
    for w, style in faces)

CSS = FONTS + """
@page { size: A4; margin: 19mm 19mm 18mm; @bottom-center { content: counter(page); font: 9pt 'Space Grotesk'; color: #6c3fc5 } }
@page :first { margin: 0; @bottom-center { content: none } }
body { font: 11pt/1.52 'IBM Plex Sans', 'DejaVu Sans', sans-serif; color: #221a33; margin: 0; -webkit-print-color-adjust: exact }
h1, h2, h3 { font-family: 'Space Grotesk'; line-height: 1.2; break-after: avoid; color: #3b2175 }
h1 { font-size: 25pt; margin: 0 0 4mm; letter-spacing: -.3pt } h2 { font-size: 15pt; margin: 8mm 0 2mm } h3 { font-size: 12pt; margin: 5mm 0 1mm }
p { margin: 0 0 2.6mm; orphans: 3; widows: 3 } b, strong { font-weight: 600 } li { margin-bottom: .8mm } ul { margin: 0 0 3mm; padding-left: 5mm } li::marker { color: #6c3fc5 }
a { color: #6c3fc5; text-decoration: none }
code { font: 9pt 'JetBrains Mono', 'DejaVu Sans Mono'; background: #f1ebfd; padding: 0 1mm; border-radius: 2pt; font-variant-ligatures: none }
pre { font: 8pt/1.45 'JetBrains Mono', 'DejaVu Sans Mono'; font-variant-ligatures: none; background: #f8f6fd; border-radius: 4pt; padding: 3mm 3.5mm; margin: 0 0 3mm; white-space: pre-wrap }
pre code { font: inherit; background: none; padding: 0 }
.stub { break-inside: avoid } .stub pre { background: #fff; border: 1.2pt dashed #8d68dd } .stub::before { content: "Your turn"; font: 500 9pt 'Space Grotesk'; color: #6c3fc5 }
pre.out { background: #3b2175; color: #fff } .short pre { break-inside: avoid } img.fig { max-width: 100%; max-height: 78mm; display: block; margin: 1mm auto 4mm }
.chapter { break-before: page } .meta { color: #5d5470; font-size: 10pt; margin-bottom: 4mm }
.box { background: #ece3fd; border-radius: 5pt; padding: 3mm 4mm; margin-bottom: 6mm; break-inside: avoid } .box div + div { margin-top: 1mm } .box b { color: #3b2175 }
.q { break-inside: avoid; margin: 4mm 0 } .lines { height: 14mm; background: repeating-linear-gradient(#fff 0 6.8mm, #cdbdf0 6.8mm 7mm) }
.cap { color: #5d5470; font-size: 9.5pt; margin-bottom: 1mm; break-after: avoid }
.cover { height: 297mm; box-sizing: border-box; padding: 30mm 22mm; background: #24154a; color: #fff; break-after: page; position: relative }
.cover h1 { font-size: 43pt; line-height: 1.06; font-weight: 700; color: #fff; margin: 0 0 8mm; letter-spacing: -1pt } .cover p { font-size: 16pt; max-width: 150mm; color: #e4d8ff }
.cover img { width: 100%; margin-top: 12mm } .cover .by { position: absolute; bottom: 22mm; font: 500 14pt 'Space Grotesk'; color: #cdb4ff }
table { border-collapse: collapse; width: 100%; margin: 3mm 0 } th { color: #3b2175 } td, th { text-align: left; padding: 1.7mm 2mm; border-bottom: .5pt solid #d8cbf3; vertical-align: top }
"""


def chrome(page, *args):
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "page.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--allow-file-access-from-files", *args, str(src)], check=True, capture_output=True)


def shoot(body, out):
    chrome(f"<!doctype html><meta charset='utf-8'>{body}", "--window-size=1200,627", "--force-device-scale-factor=2", "--hide-scrollbars", f"--screenshot={out}")


def md(text):
    return markdown.markdown(text, extensions=["tables", "sane_lists", "fenced_code"]).replace("<h1", "<h3").replace("</h1", "</h3")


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
    body = [f'<div class="cover"><h1>From Random Walks to Brain Networks</h1><p>Nine hands-on Python projects in '
            f'statistical physics, networks and neuroscience</p><img src="data:image/png;base64,{cover}"><div class="by">Mohaddeseh Mozaffari</div></div>', md(pre)]
    rows = "".join(f"<tr><td>{m['n']}</td><td><a href='#c{m['n']}'>{m['title']}</a></td><td>{m['builds']}</td><td>{m['level']}</td></tr>" for m, _ in chapters)
    body.append(f"<h1 class='chapter'>What you will build</h1><table><tr><th></th><th>Chapter</th><th>You will build</th><th>Level</th></tr>{rows}</table>")
    answers = ['<div class="chapter"><h1>Answers</h1><p>Try first, look later. Runnable versions are in the <code>solutions</code> folder.</p>']
    for (m, blocks), nb in zip(chapters, ran):
        body.append(f'<div class="chapter" id="c{m["n"]}"><h1>{m["n"]}. {m["title"]}</h1><div class="meta">{m["level"]} · about {m["minutes"]} min · '
                    f'you need: {m["needs"]}<br>Based on <a href="{m["url"]}">{m["origin"]}</a></div>'
                    f'<div class="box"><div><b>You will build</b> {m["builds"]}</div><div><b>Useful for</b> {m["used"]}</div></div>')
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
    chrome(page, "--no-pdf-header-footer", f"--print-to-pdf={root / 'workbook.pdf'}")
