"""
# 01 — Magnetic Helicity Survey of The Well MHD Datasets

Survey magnetic helicity and gauge-dependent geometry in individual MHD snapshots.

Run as notebook: `jupytext --to notebook 01_helicity_survey.py`
"""
# %% Imports
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path("../src")))

from hopfion_well.helicity import (
    compute_magnetic_helicity,
    compute_fractional_helicity,
    extract_b_field_from_well,
    generate_hopf_ranada_field,
    verify_divergence_free,
)
from hopfion_well.topology import detect_helicity_structures

# %% Configuration
DATASET = "MHD_64"
BASE_PATH = "hf://datasets/polymathic-ai/"
SPLIT = "train"
MAX_SNAPSHOTS = 10  # Set to None for full scan

# %% Try a synthetic projected Hopf-Ranada-like field first
print("=== Synthetic projected test field ===")
N = 64
B_synth = generate_hopf_ranada_field(N, L=2 * np.pi, a=1.0)
result_synth = compute_magnetic_helicity(B_synth, dx=2 * np.pi / N)
div_err = verify_divergence_free(B_synth, dx=2 * np.pi / N)

print(f"Synthetic Hopf-Ranada field (N={N}):")
print(f"  H_m = {result_synth.global_helicity:.6e}")
print(f"  Fractional helicity = {compute_fractional_helicity(B_synth, dx=2*np.pi/N):.6f}")
print(f"  div(B) error = {div_err:.2e}")
print(f"  h_rms = {np.sqrt(np.mean(result_synth.helicity_density**2)):.6e}")

structures = detect_helicity_structures(result_synth.helicity_density, dx=2 * np.pi / N)
print(f"  Detected structures: {len(structures)}")
for s in structures[:5]:
    print(f"    Local helicity (gauge dependent)={s.local_helicity:.4e}, vol={s.volume:.0f}, morph={s.morphology}")

# %% Load The Well MHD dataset
print(f"\n=== Loading {DATASET}/{SPLIT} ===")
from the_well.data import WellDataset

dataset = WellDataset(
    well_base_path=BASE_PATH,
    well_dataset_name=DATASET,
    well_split_name=SPLIT,
    n_steps_input=1,
    n_steps_output=0,
    use_normalization=False,
    return_grid=False,
)
field_names = [name for group in dataset.metadata.field_names.values() for name in group]
n_samples = len(dataset)
if MAX_SNAPSHOTS:
    n_samples = min(n_samples, MAX_SNAPSHOTS)
print(f"Dataset size: {len(dataset)} snapshots, processing {n_samples}")

# %% Run helicity survey
H_m_values = []
fractional_values = []
n_structures_list = []

for i in range(n_samples):
    sample = dataset[i]
    B = extract_b_field_from_well(sample, field_names=field_names)
    result = compute_magnetic_helicity(B)
    structs = detect_helicity_structures(result.helicity_density)

    H_m_values.append(result.global_helicity)
    fractional_values.append(compute_fractional_helicity(B))
    n_structures_list.append(len(structs))

    print(f"  [{i+1}/{n_samples}] H_m={result.global_helicity:.4e}, "
          f"fractional={fractional_values[-1]:.4f}, structs={len(structs)}")

H_m_values = np.array(H_m_values)
fractional_values = np.array(fractional_values)

# %% Plot results
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

axes[0, 0].hist(H_m_values, bins=20, edgecolor="black", alpha=0.7)
axes[0, 0].set_xlabel("Magnetic Helicity H_m")
axes[0, 0].set_ylabel("Count")
axes[0, 0].set_title("H_m Distribution")
axes[0, 0].axvline(0, color="red", linestyle="--", alpha=0.5)

axes[0, 1].hist(fractional_values, bins=20, edgecolor="black", alpha=0.7, color="orange")
axes[0, 1].set_xlabel("Fractional helicity")
axes[0, 1].set_ylabel("Count")
axes[0, 1].set_title("Fractional helicity Distribution")

axes[1, 0].bar(range(n_samples), n_structures_list, alpha=0.7, color="green")
axes[1, 0].set_xlabel("Snapshot Index")
axes[1, 0].set_ylabel("Number of Structures")
axes[1, 0].set_title("Excursion Sets per Snapshot")

axes[1, 1].scatter(np.abs(fractional_values), n_structures_list, alpha=0.7)
axes[1, 1].set_xlabel("|Fractional helicity|")
axes[1, 1].set_ylabel("Number of Structures")
axes[1, 1].set_title("|Fractional helicity| vs Structure Count")

plt.tight_layout()
figures = Path("../results/figures")
figures.mkdir(parents=True, exist_ok=True)
plt.savefig(figures / "helicity_survey.png", dpi=150, bbox_inches="tight")
plt.show()

# %% Summary
print("\n=== Summary ===")
print(f"Snapshots processed: {n_samples}")
print(f"H_m: mean={np.mean(H_m_values):.4e}, std={np.std(H_m_values):.4e}")
print(f"Fractional helicity: mean={np.mean(fractional_values):.4f}, std={np.std(fractional_values):.4f}")
print(f"|Fractional helicity| max: {np.max(np.abs(fractional_values)):.4f}")
print(f"Structures per snapshot: mean={np.mean(n_structures_list):.1f}, "
      f"max={np.max(n_structures_list)}")
