[繁體中文](README-zh-TW.md) · **v0.9.3** · 2026-12-22 · [GitHub release](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.3) · Not peer reviewed

# Hopfion (Ring) Lightning Hypothesis — Formation Timescales and Observational Tests

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25522537.svg)](https://doi.org/10.5281/zenodo.25522537)

**Kris Lai** · Aomi Labs · [ORCID](https://orcid.org/0009-0000-2223-4826) · [k@aomilabs.com](mailto:k@aomilabs.com)

Could some instances of ball lightning begin as a vortex ring with linked magnetic flux? Our Hopfion hypothesis predicts that the order in which magnetic linkage, circulation and light appear can distinguish a transient magnetic core from a purely fluid vortex.

**[Read the paper](markdown/en/hypothesis-en.md) · [PDF](output/pdf/hypothesis-en.pdf) · [Verification and migration](markdown/en/VERIFICATION-REPORT.md)**

**Main constraint.** At 4,200 K, 7.2 S/m and 0.10 m, free diffusion takes about 90.5 ns. Even at 100 mT an ideal Alfvén crossing takes 325 µs. The field is unlikely to organize by free global relaxation in this state. An earlier driven phase remains untested. These are model inputs and derived scales. Atmospheric Hopfions have yet to be established.

![R/a = 0.5, 1, 2 · i = 0°, 45°, 90°](assets/projection.png)

**Synthetic images.** A uniform emitting volume viewed under Gaussian blur. White lines mark half of the peak intensity of each image. A ring can look filled. Its outline alone cannot establish magnetic linkage. See Appendix A.

## What would distinguish the models?

| Model | Question to test |
|---|---|
| A · Fluid vortex | Can matched buoyancy and shear produce the same flow without linked flux? |
| B · Transient Hopfion candidate | Does linkage precede or accompany circulation, then fade before the light? |
| C · Driven Hopfion candidate | Does a linked field persist with the light, and can a measured source supply its losses? |

Model B is our primary question. [Zhao et al. (2024)](https://doi.org/10.1109/TPS.2024.3382930) observed a laboratory vortex develop from a luminous sphere. Their flow measurement is a useful comparator. A field reconstruction is still needed to test linkage.

## Reproduce the calculations

Use Python 3.12 from the repository root. The verification suite requires no simulation downloads.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-check.txt
python scripts/verify.py
python analysis/benchmarks.py
python analysis/optics.py
python analysis/figures.py
```

The [PDF and editable LaTeX build](latex/README.md) needs Tectonic and a Traditional Chinese font. The [MHD](contrib/the_well_mhd/) and [turbulence](contrib/the_well_turbulence/) packages are exploratory. Old scan outputs need regeneration after the v0.9 schema and field-selection changes.

## Cite this work

Cite a specific result with the v0.9.3 version DOI. Cite the whole evolving project with the concept DOI, which always resolves to the latest version. Cite v0.7 only when you refer to that historical text.

> Lai, K. (2026). *Hopfion (Ring) Lightning Hypothesis — Formation Timescales and Observational Tests* (Version 0.9.3) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25522537

```bibtex
@misc{lai2026hopfion,
  author    = {Lai, Kris},
  title     = {Hopfion (Ring) Lightning Hypothesis --- Formation Timescales and Observational Tests},
  year      = {2026},
  version   = {0.9.3},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25522537},
  url       = {https://doi.org/10.5281/zenodo.25522537},
  note      = {Preprint, not peer reviewed}
}
```

| Item | Link |
|---|---|
| v0.9.3 version DOI | [10.5281/zenodo.25522537](https://doi.org/10.5281/zenodo.25522537) |
| All versions (concept DOI) | [10.5281/zenodo.17510336](https://doi.org/10.5281/zenodo.17510336) |
| v0.7 historical DOI | [10.5281/zenodo.17510337](https://doi.org/10.5281/zenodo.17510337) |
| Zenodo record | [https://zenodo.org/records/25522537](https://zenodo.org/records/25522537) |
| GitHub release | [v0.9.3](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.3) |
| Author | Kris Lai, Aomi Labs, [ORCID 0009-0000-2223-4826](https://orcid.org/0009-0000-2223-4826) |
| License | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

The archived PDFs and LaTeX archive are the files of the v0.9.3 GitHub release and are byte-identical to the Zenodo deposit. The PDFs print the version DOI. Citation data are also provided by Zenodo and [CITATION.cff](CITATION.cff). This work has not been peer reviewed.

## Version history

- **v0.9.3** — adds a published objection to an earlier filament model [76] and a 1990 calculation of a vortex ring that traps a spark discharge's field [77]. The equations, timescales and projection results are unchanged from v0.9.2. [Zenodo](https://zenodo.org/records/25522537) · [GitHub release](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.3).
- **v0.9.2** — adds 16 references, a comparison with prior models and lifetime estimates, and an evidence level for each compared source. The equations, timescales and projection results are unchanged from v0.9.1. [Zenodo](https://zenodo.org/records/25513593) · [GitHub release](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.2).
- **v0.9.1** — corrects the author affiliation to Aomi Labs; the research content is unchanged from v0.9. [Zenodo](https://zenodo.org/records/25218839) · [GitHub release](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.1).
- **v0.9** — [GitHub release only](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9); it was never deposited on Zenodo. Corrections and attempts to falsify the hypothesis are welcome.
- **v0.8** — [physics corrections and the historical v0.7 checklist](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/blob/29a96378eb11c2a762ce41d2fd8d1ab40c8f8dbe/markdown/en/VERIFICATION-REPORT.md). The earlier 52 checks missed errors in dimensions, normalization and dynamics.
- **v0.7** — [archived edition](https://doi.org/10.5281/zenodo.17510337)

## Co-Created With

This hypothesis was co-created with the assistance of AI models and tools:

**AI Models:**
- [Claude Sonnet 4.5](https://anthropic.com/) (Anthropic) — Theoretical Draft
- [GPT-5](https://openai.com/) (OpenAI) — Theoretical Review & Structural Integration
- [Claude Opus 4](https://anthropic.com/) (Anthropic) — Document Migration & Formatting
- [Claude Opus 5.5](https://anthropic.com/) (Anthropic) — v0.8 Physics Re-audit, Corrections & Quantitative Checks
- [Claude Sonnet 5.5](https://anthropic.com/) (Anthropic) — v0.9.1 Affiliation Correction, Zenodo Archiving & Citation Synchronization
- [Claude Opus 5.6](https://anthropic.com/) (Anthropic) — v0.9.2–v0.9.3 Literature Verification, Prior-Work Comparison & Release Preparation

**Tools:**
- [OpenAI Codex](https://openai.com/codex/) — v0.9 manuscript revision, numerical checks, software corrections and typesetting
- [OpenClaw](https://github.com/openclaw/openclaw) — AI gateway & agent runtime
- [Claude Code](https://claude.ai/claude-code) — Anthropic's agentic coding tool; used for the v0.9.1, v0.9.2 and v0.9.3 releases, PDF builds and Zenodo deposits

---

## License

This work is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

You are free to share and adapt this work, provided appropriate credit is given.

The two optional packages in [contrib/](contrib/) specify BSD-3-Clause in their own metadata.
