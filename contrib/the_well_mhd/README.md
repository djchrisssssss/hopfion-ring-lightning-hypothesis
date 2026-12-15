# Magnetic helicity and morphology in The Well MHD snapshots

These exploratory diagnostics support [Problem 9](../../plan/CONTRIBUTION-01-MHD-en.md).
The repository includes synthetic tests. It makes no claim of detecting
linked field lines in [The Well](https://github.com/PolymathicAI/the_well).

## Quick start

Run from this directory.

```bash
python -m pip install -e '.[dev]'
python -m pytest -W error
python scripts/run_helicity_scan.py --dataset MHD_64 --split train --max-snapshots 10
```

The CLI reads the first N unnormalized one-frame windows in dataset order
with grid spacing `dx=1`. Adjacent snapshots can belong to the same trajectory.
The CLI defaults to Hugging Face. For local data downloaded with
`the-well-download --dataset MHD_64 --split train --first-only --base-path ./data`, pass `--base-path ./data/datasets`
to the scan CLI. The YAML is a reference. The CLI takes flags only. See [The Well sampling and channel
conventions](https://polymathic-ai.org/the_well/tutorials/dataset/) and
[MHD_64 metadata](https://huggingface.co/datasets/polymathic-ai/MHD_64/blob/main/MHD_64.yaml).

## Interpretation

- `helicity.py` reconstructs a zero-mean periodic Coulomb-gauge potential
  and reports `H_m`, the volume integral of `A·B`. For mean flux, only
  resolved fluctuations contribute to the integral. Local density still
  includes the supplied mean field. The density, its thresholded regions
  and their signed `local_helicity` integrals depend on gauge.
- `compute_fractional_helicity` gives the signed fraction of the summed
  spectral realizability bound. The compatibility alias
  `compute_relative_helicity` uses no reference field.
- `topology.py` labels the two tails of density separately using six face
  neighbors. A **ring candidate** requires an oblate mask with
  `I3/I2 >= 1.4`, Euler characteristic zero and no enclosed cavity. For a
  single connected component this means exactly one tunnel, with a
  26-connected background. Ordered inertia moments obey
  `I3 <= I1 + I2 <= 2 I2`. Even a solid disk can approach the upper bound.
  A tube has `I1/I2 <= 0.35`. The fallback `blob` includes disks.
  These empirical cuts assume isotropic voxels. Small perforations,
  coarse sampling, threshold changes and structures crossing a box face
  can change the classification. Labeling and tracking do not wrap faces.
- `spectral.py` supplies helical spectra and a heuristic for redistribution
  across scales. `energy_budget.py` supplies energies and Mach numbers.
  These and cross-frame tracking are separate from the snapshot CLI.

## Output changes in v0.9

Packed arrays require explicit channel names or a channel slice. Rerun old
scans because the previous fixed offset could read velocity. Use
`--max-snapshots` (legacy alias `--max-trajectories`). The unused
`--n-bins` option has been removed.

HDF5 groups are named `snapshot_NNNN`. Each stores `H_m`, the divergence
diagnostic, component and ring counts, and the top 50 components by
absolute local helicity. Root attributes and JSON record the cuts, channel
order, attempted and processed snapshot counts and failed indices. A
partial scan exits unsuccessfully. The series API reports `H_m` and
`h_rms`. Tracking uses `peak_abs_local_helicity`, `mean_local_helicity`
and `lifetime_helicity_correlation`. The former charge fields are removed.
Rescaling field amplitude resizes helicity quadratically.

## License

BSD-3-Clause (same as The Well)
