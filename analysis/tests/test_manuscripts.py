"""Offline checks. Bibliographic identity is separate from evidential support."""
from collections import Counter
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parents[2]
PAPERS = sorted(ROOT.glob("markdown/*/hypothesis-*.md"))


def test_bilingual_parity():
    en, tw = [p.read_text(encoding="utf-8") for p in PAPERS]
    # Translations may reorder numbers within a paragraph.
    def values(line):
        return Counter(re.findall(r"[0-9]+(?:\.[0-9]+)?|[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+", line))

    a, b = en.splitlines(), tw.splitlines()
    assert len(a) == len(b)
    for i, (s, t) in enumerate(zip(a, b), 1):
        assert values(s) == values(t), f"Check numbers on line {i}"
        assert s.count("|") == t.count("|"), f"Check tables on line {i}"
        assert s.count("#", 0, 3) == t.count("#", 0, 3)
    assert re.findall(r"```(.*?)```", en, re.S) == re.findall(r"```(.*?)```", tw, re.S)
    assert re.findall(r"^\[\d+\] .+", en, re.M) == re.findall(r"^\[\d+\] .+", tw, re.M)


def test_citations():
    for path in PAPERS:
        text = path.read_text(encoding="utf-8")
        body, refs = re.split(r"^## (?:References|參考文獻)$", text, flags=re.M)
        ids = [int(i) for i in re.findall(r"^\[(\d+)\] ", refs, re.M)]
        assert ids == list(range(1, 76))
        dois = re.findall(r"DOI: \[(.*?)\]\(https://doi.org/(.*)\)$", refs, re.M)
        assert len(dois) == len({x.lower() for x, _ in dois}) == 70
        assert all(x == y for x, y in dois)
        cited = set()
        for group in re.findall(r"\[([1-9][0-9, –]*)\]", body):
            for part in group.split(","):
                endpoints = [int(v) for v in part.split("–")]
                cited.update(range(endpoints[0], endpoints[-1] + 1))
        assert set(ids) == cited


def test_version_and_local_links():
    cff = yaml.safe_load((ROOT / "CITATION.cff").read_text())
    assert cff["version"] == cff["preferred-citation"]["version"] == "0.9.2"
    assert cff["preferred-citation"]["title"] == PAPERS[0].read_text().splitlines()[0][2:]
    for path in [*PAPERS, *ROOT.glob("README*.md"), *ROOT.glob("markdown/*/VERIFICATION*.md")]:
        text = path.read_text()
        assert "v0.9.2" in text and "2026-12-22" in text
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith(("https:", "mailto:")):
                continue
            assert (path.parent / link.split("#")[0]).exists(), (path, link)
    for pdf in ("hypothesis-en", "hypothesis-zh-TW"):
        assert (ROOT / "output/pdf" / (pdf + ".pdf")).read_bytes().startswith(b"%PDF-")
