"""Build everything from build/chapters/*.txt

    pip install -r requirements.txt nbformat nbclient ipykernel markdown pygments
    python build/build.py          # notebooks, run and checked
    python build/build.py --pdf    # also the PDF (needs Google Chrome)
"""
import re, sys
from pathlib import Path

import nbformat as nbf
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent
REPO = "MohiMozaffari/random-walks-to-brain-networks"
SETUP = '''import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["#6C3FC5", "#1B9AAA", "#E08E00", "#3D2C6B"])
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False})

unfinished = set()

def check(what, test):
    """Run one small test and say how it went."""
    try:
        ok = bool(test())
    except Exception:
        ok = False
    (unfinished.discard if ok else unfinished.add)(what)
    print("✓" if ok else "✗ not yet:", what)

def ready():
    """Stop here if an exercise above is not solved yet."""
    if unfinished:
        raise RuntimeError("Finish the exercises above first, then run their check cells again.")'''


def read(path):
    head, *parts = re.split(r"^@@(\w+)\n", path.read_text(encoding="utf-8"), flags=re.M)
    meta = dict(line.split(": ", 1) for line in head.strip().splitlines())
    meta["file"] = path.stem
    meta["n"] = int(path.stem[:2])
    return meta, [(k, t.strip("\n")) for k, t in zip(parts[::2], parts[1::2])]


def notebook(meta, blocks, solved):
    folder = "solutions" if solved else "notebooks"
    colab = f"https://colab.research.google.com/github/{REPO}/blob/main/{folder}/{meta['file']}.ipynb"
    md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
    title = f"# {meta['n']}. {meta['title']}" + (" (solutions)" if solved else "")
    cells = [md(f"{title}\n\n[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab})\n\n"
                f"**Level:** {meta['level']} · **Time:** about {meta['minutes']} min · **You need:** {meta['needs']}\n\n"
                f"**You will build:** {meta['builds']}\n\n**Useful for:** {meta['used']}\n\n"
                f"**Based on:** [{meta['origin']}]({meta['url']})"),
             code(SETUP)]
    q = 0
    for kind, text in blocks:
        if kind == "md":
            cells.append(md(text))
        elif kind == "code":
            cells.append(code("ready()\n" + text))
        elif kind == "check":
            cells.append(code(text))
        elif kind == "exercise" and solved or kind == "stub" and not solved:
            cells.append(code(text))
        elif kind == "question":
            q += 1
            cells.append(md(f"**Question {q}.** {text}" + ("" if solved else "\n\n*Your answer:*")))
        elif kind == "answer" and solved:
            cells.append(md(f"**Answer.** {text}"))
    for i, c in enumerate(cells):
        c["id"] = f"c{i:02d}"
    nb = nbf.v4.new_notebook(cells=cells)
    nb.metadata.kernelspec = {"name": "python3", "display_name": "Python 3", "language": "python"}
    return nb


def main():
    chapters = [read(p) for p in sorted((ROOT / "build/chapters").glob("*.txt"))]
    ran = []
    for meta, blocks in chapters:
        for solved in (False, True):
            nb = notebook(meta, blocks, solved)
            if solved:
                NotebookClient(nb, timeout=900).execute()
                printed = "".join(o.get("text", "") for c in nb.cells if c.cell_type == "code" for o in c.outputs)
                assert "not yet" not in printed, (meta["file"], printed)
                for c in nb.cells:
                    c.metadata.pop("execution", None)
                ran.append(nb)
                print(f"{meta['file']}: {printed.count('✓')} checks passed")
                print("   ", "\n    ".join(l for l in printed.splitlines() if "✓" not in l))
            out = ROOT / ("solutions" if solved else "notebooks") / f"{meta['file']}.ipynb"
            out.parent.mkdir(exist_ok=True)
            nbf.write(nb, out)
    if "--pdf" in sys.argv:
        from pdf import make_pdf
        make_pdf(ROOT, REPO, chapters, ran)


if __name__ == "__main__":
    main()
