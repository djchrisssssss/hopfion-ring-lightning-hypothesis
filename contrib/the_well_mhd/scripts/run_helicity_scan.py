#!/usr/bin/env python3
"""Survey single snapshots of The Well MHD datasets in dataset order.

This entry point reports Coulomb-gauge helicity and excursion-set morphology.
It performs no trajectory tracking, spectral transfer analysis or ML fitting.
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

import numpy as np

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Helicity survey on The Well MHD data")
    parser.add_argument("--dataset", default="MHD_64", choices=["MHD_64", "MHD_256"])
    parser.add_argument("--split", default="train", choices=["train", "valid", "test"])
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--base-path", help="Local data path (default is HF streaming)")
    source.add_argument("--streaming", action="store_true", help="Use HF streaming")
    parser.add_argument("--output-dir", default="results/", help="Output directory")
    parser.add_argument("--max-snapshots", "--max-trajectories", type=int,
                        help="Limit the number of one-frame samples")
    parser.add_argument("--sigma-threshold", type=float, default=3.0)
    args = parser.parse_args()
    if args.max_snapshots is not None and args.max_snapshots < 1:
        parser.error("--max-snapshots must be positive")
    if not np.isfinite(args.sigma_threshold) or args.sigma_threshold < 0:
        parser.error("--sigma-threshold must be finite and nonnegative")
    return args


def main():
    args = parse_args()
    import h5py
    from the_well.data import WellDataset

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
    from hopfion_well.helicity import (
        compute_magnetic_helicity,
        extract_b_field_from_well,
        verify_divergence_free,
    )
    from hopfion_well.topology import (
        RING_MIN_I3_I2,
        TUBE_MAX_I1_I2,
        detect_helicity_structures,
    )

    dataset = WellDataset(
        well_base_path=args.base_path or "hf://datasets/polymathic-ai/",
        well_dataset_name=args.dataset,
        well_split_name=args.split,
        n_steps_input=1,
        n_steps_output=0,
        use_normalization=False,
        return_grid=False,
    )
    field_names = [name for group in dataset.metadata.field_names.values() for name in group]
    count = min(len(dataset), args.max_snapshots or len(dataset))
    metadata = {
        "dataset": args.dataset,
        "split": args.split,
        "sampling": "single snapshots in dataset order",
        "field_names": field_names,
        "n_snapshots": count,
        "dx": 1.0,
        "gauge": "periodic Coulomb, zero-mean A",
        "local_helicity": "gauge-dependent signed integral of A dot B",
        "sigma_threshold": args.sigma_threshold,
        "min_volume": 8,
        "connectivity": "separate tails, 6-neighbor foreground, no face wrapping",
        "ring_criterion": "oblate voxel mask, one tunnel, no cavities",
        "ring_min_I3_I2": RING_MIN_I3_I2,
        "tube_max_I1_I2": TUBE_MAX_I1_I2,
        "catalog_limit": 50,
    }
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_h5 = output_dir / f"helicity_{args.dataset}_{args.split}.h5"
    helicities = []
    failed = []
    with h5py.File(output_h5, "w") as f:
        f.attrs.update(metadata)
        for index in range(count):
            try:
                B = extract_b_field_from_well(dataset[index], field_names=field_names)
                result = compute_magnetic_helicity(B, dx=metadata["dx"])
                div_err = verify_divergence_free(B, dx=metadata["dx"])
                structures = detect_helicity_structures(
                    result.helicity_density,
                    dx=metadata["dx"],
                    sigma_threshold=args.sigma_threshold,
                    min_volume=metadata["min_volume"],
                )
            except Exception:
                logger.exception("Cannot process snapshot %d", index)
                failed.append(index)
                continue

            grp = f.create_group(f"snapshot_{index:04d}")
            grp.attrs["H_m"] = result.global_helicity
            grp.attrs["div_B_error"] = div_err
            grp.attrs["n_structures"] = len(structures)
            grp.attrs["n_rings"] = sum(s.morphology == "ring" for s in structures)
            for i, s in enumerate(structures[:metadata["catalog_limit"]]):
                item = grp.create_group(f"structure_{i:03d}")
                item.attrs["volume"] = s.volume
                item.attrs["local_helicity"] = s.local_helicity
                item.attrs["morphology"] = s.morphology
                item.attrs["inertia_eigenvalues"] = s.eigenvalues
                item.attrs["peak_h"] = s.peak_helicity_density
                item.attrs["centroid"] = s.centroid
            helicities.append(result.global_helicity)
            logger.info("Snapshot %d, H_m=%.4e, structures=%d",
                        index, result.global_helicity, len(structures))

        f.create_dataset("H_m_all", data=helicities)
        f.attrs["n_processed"] = len(helicities)
        f.attrs["failed_indices"] = np.asarray(failed, dtype=np.int64)

    summary = {
        **metadata,
        "n_processed": len(helicities),
        "failed_indices": failed,
        "H_m_mean": float(np.mean(helicities)) if helicities else None,
        "H_m_std": float(np.std(helicities)) if helicities else None,
    }
    summary_path = output_dir / f"summary_{args.dataset}_{args.split}.json"
    summary_path.write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n")
    logger.info("Results saved to %s and %s", output_h5, summary_path)
    if failed or not count:
        raise SystemExit(f"Scan incomplete ({len(helicities)}/{count} snapshots)")


if __name__ == "__main__":
    main()
