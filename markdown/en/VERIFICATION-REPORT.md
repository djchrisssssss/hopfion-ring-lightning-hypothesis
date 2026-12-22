# Verification report — Hopfion (Ring) Lightning Hypothesis

**v0.9.3 · 2026-12-22 · GitHub release** · [Paper](hypothesis-en.md) · [繁體中文](../zh-TW/VERIFICATION-REPORT-zh-TW.md)

The calculations constrain a model. They supply no direct observation of a magnetic Hopfion in air. The manuscript retains the linked-core hypothesis as a candidate during formation. A fluid vortex and sustained driving provide competing explanations.

## What was checked

| Question | Check and result | What remains open |
|---|---|---|
| Can the field relax freely? | For 4,200 K, 7.2 S/m, L = 0.10 m and 100 mT, diffusion takes 90.5 ns and ideal transit 325 µs. Their ratio S is 2.78 × 10⁻⁴. | The assumed single-fluid state does not support free global Alfvénic relaxation. The early driven state needs its own history. |
| What powers the light? | Magnetic energy is 0.33–32.55 J at 10–100 mT rms over a sphere of diameter 25 cm. The Joule terms cancel in the combined energy equation. | Radiative efficiency, composition, mixing and boundary power are unspecified. |
| What proves linkage? | Gauss integration recovers −1, +1 and 0 for oriented synthetic controls. Global helicity alone does not identify the field geometry. | Reconstruct field lines and bound uncertainties before inferring a linked core. |
| Can a null exclude all models? | Changing the prescribed dipole fraction from 1 to 0.01 changes the axial 1 m field from 97.66 to 0.98 µT. With zero mutual helicity, +2 and −1 conserve +1. | A null excludes only detectable parameter ranges. Opposite signs alone cannot falsify conservation. |
| Can a ring look round? | At blur 0.4 and half-peak q ≥ 0.85, the isotropic pass fractions for R/a = 0.5, 1, 2 are 52.3%, 27.1%, 20.2%. Two resolutions agree within 0.1 percentage point. | This is one synthetic image model. Witness descriptions are uncalibrated. |

## Reproduction

Follow the [root instructions](../../README.md). Run `python scripts/verify.py` with the pinned Python 3.12 dependencies. It runs the original sensitivity and voxel scripts, the SI benchmarks and the offline tests with warnings treated as errors. The tests exercise the cylindrical projection, analytic field modes, morphology controls, cooling fits, bilingual parity and synthetic CLI success and failure paths. The CLI tests substitute a small in-memory dataset and read the actual HDF5 and JSON outputs. No full The Well scan, atmospheric reconstruction, discharge experiment or trained model is included.

For the release check we also installed both packages in a separate environment. The Well 1.2.0 read two synthetic HDF5 frames per CLI. Doubling the magnetic field quadrupled the magnetic helicity and doubling the velocity quadrupled the mean enstrophy. Both scans exported the expected channel order and frame counts. These checks used local files.

The v0.9 comparison tables use rounded conductivities from [benchmarks.py](../../analysis/benchmarks.py). The older [sensitivity calculation](../../analysis/self_consistency.py) retains intermediate precision, so its last digit can differ. The [optical quadrature](../../analysis/optics.py) replaces the coarse three-view voxel estimates in Appendix A. [Build both PDFs or export LaTeX](../../latex/README.md).

All 77 numbered entries agree between languages. Of the 71 listed DOIs, the 55 in the v0.9.1 release returned matching Crossref identifiers on 2026-12-15. The 15 added in v0.9.2 were resolved on 2026-12-22, and their titles, first authors, years, volumes and pages matched Crossref. The DOI of [76], added in v0.9.3, was checked the same way on that date. Entries [4], [26], [43], [47], [65] and [77] have no DOI listed. We checked [65] and [77] against the scans on the JETP site. Metadata matching does not verify the full text of every reference. The [historical v0.7 checklist and v0.8 corrections](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/blob/29a96378eb11c2a762ce41d2fd8d1ab40c8f8dbe/markdown/en/VERIFICATION-REPORT.md) remain available for comparison.

## Evidence behind the prior-work comparison

The comparison was added in v0.9.2 and checked on 2026-12-22. Entries [76] and [77] were added in v0.9.3 and read in full. Full text means that we read the passages on ball lightning, geometry and lifetime. It does not mean a page-by-page review.

| Level | References | Use in the manuscript |
|---|---|---|
| Full text | [11], [12], [60], [61], [62], [65], [67], [68], [71], [72], [73], [74], [76], [77] | Statements on geometry, linkage and lifetime |
| Published only as an abstract | [49], [50] | Limited to what the abstract supports |
| Abstract only | [13], [48], [56], [63], [64], [66], [69], [70], [75] | Limited to what the abstract supports |
| Bibliographic record only | [10] | Its linked magnetic lines are described by the same authors in [11] |
| Not reread for v0.9.2 or v0.9.3 | [8], [9], [26], [27], [47] | Existing citations retained |

We read arXiv versions of [60], [61], [71], [72], [73] and [74], which can differ from the journal text. For [74] we also checked the journal abstract.

- The passages we read contain no comparison of formation with loss at one reference state, no viewing-angle fractions for a blurred ring and no test based on the order of linkage, circulation and light. This is not proof that no precedent exists.
- Garrett [76] commented on the 1998 model [11], not on the later force-free version [12]. We recomputed his filament time and found the same order of magnitude or shorter for the two gas densities we assumed.
- Vlasov [77] does not mention ball lightning. That its field lines are not linked is our reading of its equations. The calculated 2 s depends on a layer of relativistic electrons and is not a resistive time for weakly ionized air.
- We could not read the full texts of Tsui [13, 63]. The conductivity and temperature assumed by Tsui remain unverified.
- A search of Russian sources found [77]. A Chinese paper by the first author of [69] (Wu, 1989, *Acta Physica Sinica* 38, 1833) was located but not read, so it is not cited. CNKI and eLIBRARY.ru were not searched. Both literatures remain poorly covered.
- The 1.26 × 10⁻⁴ s diffusion time compared with [12] is the existing 10⁴ S/m row of the §8A.1 table. No timescale or projection calculation was changed.

## Migration to the 0.2.0 analysis packages

- Use `global_helicity` or `H_m`. The physical field has no automatic integer charge. The `hopf_charge`, `Q_H` and local charge outputs are removed. Local helicity depends on the chosen gauge. Tracking and catalog field names are listed in the [MHD guide](../../contrib/the_well_mhd/README.md).
- Use `compute_fractional_helicity` for the signed spectral fraction. Its compatibility alias `compute_relative_helicity` does not compute the reference-field quantity in §2.2. The projection sign and real FFT weights have been corrected. First derivatives zero the Nyquist component on each even axis. Derivative-null modes do not enter the helicity bound.
- Regenerate earlier scans. The [MHD_64 field list](https://huggingface.co/datasets/polymathic-ai/MHD_64/blob/main/MHD_64.yaml) places the magnetic components before velocity. The old fixed offset could select velocity. Supply channel names or an explicit slice. Use `--max-snapshots` and HDF5 groups `snapshot_NNNN`. The old `--max-trajectories` flag is an alias. Remove unused `--n-bins`. Samples are individual windows, potentially from one trajectory.
- The old ring criterion required I₃/I₂ > 3 although physical principal moments satisfy I₃ ≤ I₁ + I₂ ≤ 2 I₂. The new detector checks an oblate voxel mask for one tunnel and no enclosed cavity. A ring label describes shape only. Periodic face wrapping remains unsupported in segmentation.
- For [cooling fits](../../contrib/the_well_turbulence/README.md), an unsupported peak gives an infinite uncertainty. With no valid observations the time is NaN. Treat these as missing constraints.
