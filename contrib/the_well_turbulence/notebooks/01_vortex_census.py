"""
# 01 — Vortex Census of The Well Turbulence Datasets

Counts vortex candidates in individual turbulent_radiative_layer_2D snapshots.

Run as notebook: `jupytext --to notebook 01_vortex_census.py`
"""
# %% Imports
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path("../src")))

from hopfion_turb.vortex_detection import compute_vortex_census, extract_velocity_from_well

# %% Configuration
DATASET = "turbulent_radiative_layer_2D"
BASE_PATH = "hf://datasets/polymathic-ai/"
SPLIT = "train"
MAX_SNAPSHOTS = 10  # Set to None for full scan

# %% Validate with synthetic vortex
print("=== Validating vortex detection on synthetic Lamb-Oseen vortex ===")
N = 64
x = np.linspace(-5, 5, N, endpoint=False)
X, Y = np.meshgrid(x, x, indexing="ij")
r = np.sqrt(X**2 + Y**2)

# Lamb-Oseen vortex
Gamma = 10.0
r_c = 1.0
v_theta = Gamma / (2 * np.pi * np.maximum(r, 0.01)) * (1 - np.exp(-r**2 / r_c**2))
v = np.stack([
    -v_theta * Y / np.maximum(r, 0.01),
    v_theta * X / np.maximum(r, 0.01),
])

cores, fields = compute_vortex_census(v, dx=10.0/N, periodic=False, sigma_threshold=1.5)
print(f"Synthetic Lamb-Oseen vortex (N={N}):")
print(f"  Q field shape: {fields.Q_criterion.shape}")
print(f"  Detected cores: {len(cores)}")
for c in cores[:3]:
    print(f"    peak_Q={c.peak_Q:.4f}, vol={c.volume}, centroid={c.centroid}")

# %% Load The Well turbulence dataset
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
periodic = set(dataset.metadata.boundary_condition_types) == {"PERIODIC"}
n_samples = len(dataset)
if MAX_SNAPSHOTS:
    n_samples = min(n_samples, MAX_SNAPSHOTS)
print(f"Dataset size: {len(dataset)} snapshots, processing {n_samples}")

# %% Run vortex census
all_cores = []
all_mean_Q = []
all_mean_enstrophy = []

for i in range(n_samples):
    sample = dataset[i]

    v_data = extract_velocity_from_well(sample, field_names)
    cores, vf = compute_vortex_census(v_data, periodic=periodic, sigma_threshold=2.0)
    all_cores.append(cores)
    all_mean_Q.append(np.mean(vf.Q_criterion))
    all_mean_enstrophy.append(np.mean(vf.enstrophy))

    print(f"  [{i+1}/{n_samples}] cores={len(cores)}, <Q>={np.mean(vf.Q_criterion):.4e}")

# %% Plot results
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

n_cores_list = [len(c) for c in all_cores]
axes[0].bar(range(len(n_cores_list)), n_cores_list, alpha=0.7)
axes[0].set_xlabel("Snapshot Index")
axes[0].set_ylabel("Number of Vortex Cores")
axes[0].set_title("Vortex Cores per Snapshot")

axes[1].plot(all_mean_Q, "o-", alpha=0.7)
axes[1].set_xlabel("Snapshot Index")
axes[1].set_ylabel("Mean Q-criterion")
axes[1].set_title("Mean Q per Snapshot")

axes[2].plot(all_mean_enstrophy, "s-", alpha=0.7, color="red")
axes[2].set_xlabel("Snapshot Index")
axes[2].set_ylabel("Mean Enstrophy")
axes[2].set_title("Mean Enstrophy per Snapshot")

plt.tight_layout()
figures = Path("../results/figures")
figures.mkdir(parents=True, exist_ok=True)
plt.savefig(figures / "vortex_census.png", dpi=150, bbox_inches="tight")
plt.show()

# %% Summary
print("\n=== Summary ===")
print(f"Snapshots processed: {len(all_cores)}")
print(f"Total vortex cores: {sum(n_cores_list)}")
print(f"Cores per snapshot: mean={np.mean(n_cores_list):.1f}, max={max(n_cores_list) if n_cores_list else 0}")
print(f"Mean Q: {np.mean(all_mean_Q):.4e}")
print(f"Mean enstrophy: {np.mean(all_mean_enstrophy):.4e}")
