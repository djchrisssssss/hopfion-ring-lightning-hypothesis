# Vortex diagnostics in The Well turbulence snapshots

These exploratory tools support [Problem 1](../../plan/CONTRIBUTION-02-TURBULENCE-en.md).
The tests use synthetic data. The repository supplies no measured cooling
optimum or atmospheric lifetime constraint.

## Quick start

Run from this directory.

```bash
python -m pip install -e '.[dev]'
python -m pytest -W error
python scripts/run_vortex_detection.py --dataset turbulent_radiative_layer_2D --split train --max-snapshots 10
```

The CLI reads one unnormalized frame per [WellDataset window](https://polymathic-ai.org/the_well/tutorials/dataset/)
in dataset order. Consecutive frames can belong to one trajectory. It
selects velocity by channel name, computes gradients with `dx=1` and uses
periodic differencing only when all reported boundaries are periodic.
For mixed boundaries it uses one-sided differences at all edges, so
interpret near-edge values with care. The Q criterion compares rotation
and strain. The catalog's circulation proxy sums vorticity magnitude
times cell area and lacks orientation or a defined integration surface in 3D.

Use `--base-path` for local files. The CLI defaults to Hugging Face and
accepts flags only. The YAML is a reference for possible analyses.
`--max-snapshots` replaces `--max-trajectories`, which remains an alias.
HDF5 groups are named `snapshot_NNNN`. JSON reports counts per snapshot,
the channel order and failed indices. A partial scan exits unsuccessfully.

## Separate analyses

- `structure_tracking.py` matches cores by centroid distance and volume.
  Supply consecutive frames from one trajectory at a time. The empirical
  survival curve treats recorded track lengths as complete.
- `cooling_analysis.py` fits lifetime versus log cooling time. Empty bins
  have zero counts and NaN summary values. Missing observations are
  excluded. A monotone response, tied maxima or an unsupported fit returns
  the best sampled time with infinite uncertainty. No data gives NaN time.
  A fitted peak needs at least four distinct bins for a finite standard
  error, which assumes independent, equal-variance bin means.
- `boundary_layer.py` and the atmospheric mapping helper use illustrative
  physical assumptions. They require independent calibration.

The CLI and notebook count candidates in snapshots. They do not perform
these lifetime, cooling or boundary-layer analyses.

## License

BSD-3-Clause (same as The Well)
