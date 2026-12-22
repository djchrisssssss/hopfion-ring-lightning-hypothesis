#!/usr/bin/env python3
"""Typeset both manuscripts with markdown-it-py and Tectonic."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis"
MD = MarkdownIt("commonmark", {"html": False}).enable("table")
ESC = str.maketrans({**{c: "\\" + c for c in "#$%&_{}"},
                     "\\": r"\textbackslash{}", "^": r"\textasciicircum{}", "~": r"\textasciitilde{}"})
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉ᵢⱼ", "0123456789ij")
SYMBOL = re.compile(r"[A-Za-zΑ-ω]+_[A-Za-zΑ-ω]+|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+|[₀-₉ᵢⱼ]+|\^\([−0-9/]+\)|"
                    r"[Α-Ωα-ωℓ⅔→⇒∂∇−√∝∫≈≠≤≥≪≫≲≳★~]|\[[1-9]\d*(?:[,– -]+\d+)*\]")


def math_token(s):
    if "_" in s:
        base, sub = s.split("_")
        if len(sub) > 1:
            sub = r"\mathrm{" + sub + "}"
        return base + "_{" + sub + "}"
    if ord(s[0]) in SUP:
        return "^{" + s.translate(SUP) + "}"
    if ord(s[0]) in SUB:
        return "_{" + s.translate(SUB) + "}"
    if s.startswith("^("):
        return "^{" + s[2:-1] + "}"
    return {"⅔": r"\tfrac{2}{3}", "~": r"\sim", "√": r"\surd"}.get(s, s)


def text(s):
    s = re.sub(r'"([^"]+)"', r'“\1”', s)
    parts, start = [], 0
    for match in SYMBOL.finditer(s):
        parts.append(s[start:match.start()].translate(ESC))
        token = match[0]
        if token.startswith("["):
            parts.append(re.sub(r"\d+", r"\\hyperlink{ref\g<0>}{\g<0>}", token))
        else:
            parts.append("$" + math_token(token) + "$")
        start = match.end()
    rendered = ("".join(parts) + s[start:].translate(ESC)).replace("$$", "")
    # xeCJK drops an ordinary space after a closing quotation mark.
    return rendered.replace("∇$ × ", "∇$~×~").replace("” ", "”\\ ")


def equations(source):
    # Translate the linear Unicode notation in the two manuscripts.
    lines = []
    for line in source.strip().splitlines():
        line = line.replace("Σᵢ<ⱼ", r"\sum_{i<j}").replace("Σᵢ", r"\sum_{i}")
        line = line.replace("√(μ₀ρ)", r"\sqrt{μ₀ρ}").replace("·", r"\cdot{}")
        line = SYMBOL.sub(lambda m: math_token(m[0]), line)
        line = re.sub(r"\b(Re|Im|Tw|Wr|Lk|Rm)(?=\b|_)", r"\\mathrm{\1}", line)
        line = re.sub(r"\b(cos|sin|ln)\b", r"\\\1", line)
        line = re.sub(r"\b(Wb|ns)\b", r"\\,\\mathrm{\1}", line)
        line = re.sub(r"\bd([VtrE(])", r"\\mathrm{d}\1", line)
        line = re.sub(r",\s{2,}", r",\\qquad ", line)
        line = line.replace("v*", "v^{*}").replace("∫∫", r"\iint ")
        lines.append(line.strip())
    # Align a continued equality with the first line.
    if len(lines) == 2 and lines[1].startswith("="):
        return r"\[\begin{aligned}" + r" \\ ".join(
            line.replace("=", "&=", 1) for line in lines) + r"\end{aligned}\]"
    return r"\[\begin{gathered}" + " \\\\\n".join(lines) + r"\end{gathered}\]"


def inline(node):
    kind = node.type
    if kind == "text":
        # CommonMark leaves ** around some CJK phrases adjacent to punctuation.
        return re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", text(node.content))
    if kind == "code_inline":
        return r"\nolinkurl{" + node.content + "}"
    if kind in ("softbreak", "hardbreak"):
        return " " if kind == "softbreak" else r"\\"
    body = "".join(map(inline, node.children))
    if kind == "link":
        url = node.attrs["href"]
        if len(node.children) == 1 and node.children[0].type == "text":
            label = node.children[0].content
            if label.endswith(".py") or label.startswith("10."):
                body = r"\nolinkurl{" + label + "}"
        return r"\href{" + url.replace("%", r"\%") + "}{" + body + "}"
    if kind == "em" and re.search("[一-龥]", body):
        return r"{\color{sea}" + body + "}"
    if kind in ("strong", "em"):
        return (r"\textbf{" if kind == "strong" else r"\emph{") + body + "}"
    if kind in ("inline", "td", "th", "paragraph", "list_item", "root"):
        return body
    raise ValueError(f"Unexpected inline node {kind}: {node.content}")


def table(node):
    rows = [[inline(cell) for cell in row.children]
            for section in node.children for row in section.children]
    n = len(rows[0])
    # A wide model comparison, when present, needs repeated labels across two tables.
    if n == 6 and rows[0][-1] != "DOI":
        return "\n".join(longtable([[row[i] for i in indices] for row in rows], widths)
                         for indices, widths in [([0, 1, 2, 3], [19, 29, 26, 26]),
                                                 ([0, 4, 5], [19, 37, 44])])
    widths = {2: [34, 66], 3: [30, 30, 40], 4: [22, 26, 23, 29],
              5: [19, 19, 22, 18, 22],
              6: [7, 14, 28, 14, 15, 22]}[n]
    if rows[0][0] in ("Quantity", "物理量", "項目") and n == 3:
        widths = [29, 26, 45]
    elif rows[0][0] == "R/a":
        widths = [12, 26, 29, 33]
    return longtable(rows, widths)


def longtable(rows, widths):
    # Subtract inter-column glue before computing paragraph column widths.
    spec = "".join(r">{\raggedright\arraybackslash}p{" + f"{w/100:.2f}" + r"\tablewidth}"
                   for w in widths)
    size = r"\fontsize{9.3}{10.6}\selectfont" if rows[0][0] in ("Property", "Year") else r"\small"
    lines = [r"\Needspace{6\baselineskip}\begingroup" + size,
             r"\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.17}",
             rf"\tablewidth=\dimexpr\linewidth-{2 * (len(widths)-1)}\tabcolsep\relax",
             r"\begin{longtable}{@{}" + spec + r"@{}}", r"\toprule",
             " & ".join(r"\sffamily\bfseries\color{sea} " + label for label in rows[0])
             + r" \\ \midrule\endhead", r"\bottomrule\endfoot"]
    for row in rows[1:]:
        lines.append(" & ".join(row) + r" \\[3pt]")
    lines.append(r"\end{longtable}\endgroup")
    return "\n".join(lines)


def render(source, directory, lang):
    tree = SyntaxTreeNode(MD.parse(source.read_text(encoding="utf-8")))
    for node in tree.walk():
        if node.type == "link" and "://" not in node.attrs["href"]:
            path = (source.parent / node.attrs["href"]).resolve().relative_to(ROOT)
            kind = "tree" if (ROOT / path).is_dir() else "blob"
            node.attrs["href"] = f"{REPO}/{kind}/v0.9.3/{path.as_posix()}"
    nodes = iter(tree.children)
    title = next(nodes).children[0].content
    main, _, subtitle = title.partition(" — ")
    if lang == "zh-TW" and "：" in main:
        main, subtitle = main.split("：", 1)
    result = [r"\paperTitle{" + text(main) + "}{" + text(subtitle) + "}"]
    for node in nodes:
        kind = node.type
        if kind == "heading":
            name = node.children[0].content
            if name.startswith(("Appendix A", "附錄 A")):
                result.append(r"\clearpage\small\renewcommand{\maxFigureHeight}{0.385\textheight}")
            if name in ("References", "參考文獻"):
                result.append(r"\clearpage\linespread{1.02}\small\setlength{\parskip}{3pt}")
            if name.startswith(("Observational data", "觀測數據", "Experimental and Numerical Hopfion Milestones", "實驗與數值 Hopfion 里程碑")):
                result.append(r"\Needspace{28\baselineskip}")
            section = "section" if node.tag == "h2" else "subsection"
            space = 8 if section == "section" else 5
            result.append(rf"\Needspace{{{space}\baselineskip}}\{section}" +
                          r"{\texorpdfstring{" + inline(node.children[0]) + "}{" + name.translate(ESC) + "}}")
        elif kind == "paragraph":
            paragraph = node.children[0]
            ref = re.match(r"\[(\d+)\]\s+", paragraph.content)
            if ref:
                body = inline(SyntaxTreeNode(MD.parseInline(paragraph.content[ref.end():])))
                result.append(r"\entry{" + ref[1] + "}{" + body + "}")
            elif paragraph.children[0].type == "image":
                image = (source.parent / paragraph.children[0].attrs["src"]).resolve()
                if image.parent != ROOT / "assets" or image.suffix != ".png":
                    raise ValueError(f"Unexpected figure: {image}")
                shutil.copyfile(image, directory / image.name)
                caption = next(nodes)
                if caption.type != "paragraph":
                    raise ValueError(f"Expected caption after {image}")
                result.append(r"\paperFigure{" + image.name + "}{" + inline(caption) + "}")
            else:
                result.append(inline(paragraph))
        elif kind in ("bullet_list", "ordered_list"):
            env = "itemize" if kind == "bullet_list" else "enumerate"
            result.append(r"\begin{" + env + "}\n" +
                          "\n".join(r"\item " + inline(item) for item in node.children)
                          + "\n" + r"\end{" + env + "}")
        elif kind == "table":
            result.append(table(node))
        elif kind == "fence":
            result.append(equations(node.content))
        elif kind == "blockquote":
            result.append(r"\begin{quote}" + "\n\n".join(map(inline, node.children)) + r"\end{quote}")
        elif kind != "hr":
            raise ValueError(f"Unexpected block {kind}")
    template = (ROOT / "latex/paper.tex").read_text(encoding="utf-8")
    template = template.replace("@LANGUAGE@", r"\Chinesetrue" if lang == "zh-TW" else "")
    template = template.replace("@TITLE@", title.translate(ESC)).replace("@LANG@", lang)
    template = template.replace("@SHORT@", text(main)).replace("@BODY@", "\n\n".join(result))
    targets = set(re.findall(r"\\entry\{(\d+)\}", template))
    cited = set(re.findall(r"\\hyperlink\{ref(\d+)\}", template))
    if cited - targets:
        raise ValueError(f"Missing bibliography entries in {lang}: {sorted(cited - targets)}")
    tex = directory / (source.stem + ".tex")
    tex.write_text(template, encoding="utf-8")
    return tex


def build(directory, tex_only):
    directory.mkdir(parents=True, exist_ok=True)
    for lang in ("en", "zh-TW"):
        source = ROOT / f"markdown/{lang}/hypothesis-{lang}.md"
        tex = render(source, directory, lang)
        if tex_only:
            print(tex)
            continue
        subprocess.run(["tectonic", "-Z", "deterministic-mode", "--keep-logs", tex.name], cwd=directory, check=True,
                       env={**os.environ, "SOURCE_DATE_EPOCH": "1797897600"})
        log = tex.with_suffix(".log").read_text(encoding="utf-8")
        if "Missing character:" in log:
            raise ValueError(f"Missing glyphs in {lang}")
        destination = ROOT / "output/pdf" / tex.with_suffix(".pdf").name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(tex.with_suffix(".pdf"), destination)
        print(destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tex-only", action="store_true",
                        help="write standalone LaTeX sources and figures in output/tex/ without compiling")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        build(ROOT / "output/tex" if args.tex_only else Path(tmp), args.tex_only)
