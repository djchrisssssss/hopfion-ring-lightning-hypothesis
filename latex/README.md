# Building the papers

Edit the two manuscripts under `markdown/` and regenerate the PDFs from the repository root. The release build used Python 3.9, markdown-it-py 3.0.0, Tectonic 0.17.0 and PingFang TC. Install Tectonic on your PATH. The Traditional Chinese edition uses Noto Serif CJK TC when installed and falls back to PingFang TC on macOS.

```sh
python3 -m pip install 'markdown-it-py==3.0.0'
python3 scripts/build_papers.py
```

Tectonic downloads TeX packages and fonts on first use. The build fixes the release date, checks the TeX logs for missing glyphs and writes both editions to `output/pdf/`. Changing the TeX bundle or system font can change line and page breaks.

To export editable LaTeX, run `python3 scripts/build_papers.py --tex-only`. This writes two self-contained TeX files and their shared figures to `output/tex/`. From that directory, compile either manuscript with `tectonic hypothesis-en.tex` or `tectonic hypothesis-zh-TW.tex`.

## Source conventions

- Use the first H1 for the title. Separate the subtitle with a spaced em dash in English or a full-width colon in Chinese. H2 and H3 become PDF bookmarks.
- Write the paper’s displayed equations as fenced Unicode expressions. The converter handles the notation used in these manuscripts. Check any new notation in the PDF.
- Place each PNG link on its own line and its caption in the next paragraph. Keep the figures in `assets/`.
- Start bibliography entries with a bracketed number followed by a space. Citation links jump to that number.
- Review line wrapping after table edits. Long tables repeat the header when they continue on a new page.
