"""Offline regression checks for the archived-edition citation data."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
VERSION_DOI = "10.5281/zenodo.25513593"
CONCEPT_DOI = "10.5281/zenodo.17510336"
V07_DOI = "10.5281/zenodo.17510337"
ORCID = "0009-0000-2223-4826"
FILES = [ROOT / "README.md", ROOT / "README-zh-TW.md", ROOT / "CITATION.cff",
         ROOT / "markdown/en/hypothesis-en.md", ROOT / "markdown/zh-TW/hypothesis-zh-TW.md"]


def test_cff_preferred_citation():
    cff = yaml.safe_load((ROOT / "CITATION.cff").read_text())
    pref = cff["preferred-citation"]
    assert pref["doi"] == VERSION_DOI and pref["version"] == "0.9.2"
    assert pref["url"] == f"https://doi.org/{VERSION_DOI}"
    assert "doi" not in cff, "the paper DOI must not be labelled as the software DOI"
    assert CONCEPT_DOI not in pref["doi"] and V07_DOI not in pref["doi"]
    for author in (cff["authors"][0], pref["authors"][0]):
        assert author["affiliation"] == "Aomi Labs"
        assert author["orcid"] == f"https://orcid.org/{ORCID}"


def test_dois_agree_across_files():
    for path in FILES:
        text = path.read_text()
        assert VERSION_DOI in text, path
        assert not re.search(r"doi\.org/https?://", text), path
        assert not re.search(r"NEW_VERSION_DOI|TODO_DOI|XXXX|10\.5281/zenodo\.0+\b", text), path
    for path in FILES[:2]:
        text = path.read_text()
        assert CONCEPT_DOI in text and V07_DOI in text, path


def test_v07_doi_is_never_the_current_edition():
    for path in FILES[:2]:
        for line in path.read_text().splitlines():
            if V07_DOI in line and "v0.9.2" in line.lower() and "|" not in line:
                raise AssertionError((path, line))


def test_bibtex_in_readmes_is_consistent():
    entries = []
    for path in FILES[:2]:
        match = re.search(r"```bibtex\n(.*?)\n```", path.read_text(), re.S)
        assert match, path
        entry = match.group(1)
        assert entry.count("{") == entry.count("}")
        fields = dict(re.findall(r"^\s*(\w+)\s*=\s*\{(.*)\},?$", entry, re.M))
        assert fields["doi"] == VERSION_DOI and fields["version"] == "0.9.2"
        assert fields["author"] == "Lai, Kris" and fields["year"] == "2026"
        entries.append(entry)
    assert entries[0] == entries[1]


def test_orcid_format_and_no_affiliation_drift():
    assert re.fullmatch(r"\d{4}-\d{4}-\d{4}-\d{3}[\dX]", ORCID)
    for path in FILES:
        text = path.read_text()
        assert "Scallop Labs" not in text, path
