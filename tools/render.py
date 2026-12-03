#!/usr/bin/env python3
"""Render Markdown with Pandoc and XeLaTeX.

    python tools/render.py build/paper.md

Writes a readable HTML file and a PDF with the same base name. Draft outputs
carry the source commit; released outputs can be rendered with ``--release``.
The PDF engine supports the manuscript's LaTeX mathematics directly.
"""

import html
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import records as R  # noqa: E402


def commit():
    r = subprocess.run(["git", "-c", "safe.directory=" + R.ROOT, "rev-parse", "--short", "HEAD"],
                       cwd=R.ROOT, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else "no commit"


def render(src, release=False):
    if not shutil_which("pandoc"):
        print("Pandoc is required; install Pandoc and XeLaTeX to render the manuscript.")
        return 1
    stem = os.path.splitext(src)[0]
    text = R.read_text(src)
    stamp = "" if release else "> **DRAFT · %s**\n\n" % commit()
    content = stamp + text
    common = ["--from=markdown+tex_math_dollars+tex_math_single_backslash+raw_tex"]

    html_result = subprocess.run(["pandoc"] + common + ["--to=html5", "--mathjax"],
                                 input=content, capture_output=True, text=True, encoding="utf-8")
    if html_result.returncode:
        print("Pandoc HTML rendering failed:\n" + html_result.stderr)
        return html_result.returncode
    page = ("<!DOCTYPE html><html><head><meta charset=\"utf-8\"><title>%s</title>"
            "<style>body{font:11pt/1.5 Georgia,serif;max-width:48em;margin:2em auto;padding:0 1em}"
            "h1,h2,h3{font-family:Arial,sans-serif}code,pre{font-family:Consolas,monospace}"
            "table{border-collapse:collapse}td,th{border:1px solid #bbb;padding:.2em .5em}</style>"
            "</head><body>%s</body></html>" % (html.escape(os.path.basename(stem)), html_result.stdout))
    R.write_text(stem + ".html", page)

    pdf_result = subprocess.run(["pandoc"] + common + ["--output=" + stem + ".pdf",
                                                        "--pdf-engine=xelatex",
                                                        "-V", "mainfont=Latin Modern Roman"],
                                input=content, capture_output=True, text=True, encoding="utf-8")
    if pdf_result.returncode or not os.path.isfile(stem + ".pdf"):
        print("Pandoc/XeLaTeX PDF rendering failed:\n" + pdf_result.stderr)
        return pdf_result.returncode or 1
    print("wrote %s.html and %s.pdf" % (stem, stem))
    return 0


def shutil_which(command):
    # Keep the renderer standard-library-only while honoring the current PATH.
    import shutil
    return shutil.which(command)


def main(argv):
    if argv == ["--release"]:
        return render(R.path("build", "paper.md"), release=True)
    if len(argv) == 1 and os.path.isfile(argv[0]):
        return render(os.path.abspath(argv[0]))
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
