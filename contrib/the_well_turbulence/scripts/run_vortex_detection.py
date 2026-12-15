#!/usr/bin/env python3
"""Detect vortices in individual snapshots of The Well turbulence datasets.

Usage:
    python run_vortex_detection.py --dataset turbulent_radiative_layer_2D --split train
    python run_vortex_detection.py --dataset turbulence_gravity_cooling --split train --max-snapshots 100
"""

from __future__ import annotations

import argparse
import json
import logging
import time
from pathlib import Path

import numpy as np

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Vortex census on The Well turbulence data")
    parser.add_argument(
        "--dataset", default="turbulent_radiative_layer_2D",
        choices=["turbulence_gravity_cooling", "turbulent_radiative_layer_2D", "turbulent_radiative_layer_3D"],
    )
    parser.add_argument("--split", default="train")
    parser.add_argument("--base-path", default=None)
    parser.add_argument("--output-dir", default="results/")
    parser.add_argument("--max-snapshots", "--max-trajectories", type=int,
                        help="Limit the number of one-frame samples")
    parser.add_argument("--sigma-threshold", type=float, default=2.0)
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

    import sys
    sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
    from hopfion_turb.vortex_detection import compute_vortex_census, extract_velocity_from_well

    base_path = args.base_path or "hf://datasets/polymathic-ai/"
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info(f"Loading {args.dataset}/{args.split}")

    dataset = WellDataset(
        well_base_path=base_path,
        well_dataset_name=args.dataset,
        well_split_name=args.split,
        n_steps_input=1,
        n_steps_output=0,
        use_normalization=False,
        return_grid=False,
    )
    field_names = [name for group in dataset.metadata.field_names.values() for name in group]
    periodic = set(dataset.metadata.boundary_condition_types) == {"PERIODIC"}
    count = min(len(dataset), args.max_snapshots or len(dataset))
    logger.info(f"Processing {count} snapshots")
    metadata = {
        "dataset": args.dataset,
        "split": args.split,
        "sampling": "single snapshots in dataset order",
        "field_names": field_names,
        "n_snapshots": count,
        "dx": 1.0,
        "sigma_threshold": args.sigma_threshold,
        "periodic_gradients": periodic,
    }
    failed = []
    output_h5 = output_dir / f"vortex_{args.dataset}_{args.split}.h5"
    all_stats = []

    with h5py.File(output_h5, "w") as f:
        f.attrs.update(metadata)

        for index in range(count):
            t_start = time.time()

            try:
                sample = dataset[index]
                v = extract_velocity_from_well(sample, field_names)
                if not np.isfinite(v).all():
                    raise ValueError("Expected finite velocity components")

                cores, fields = compute_vortex_census(
                    v, dx=metadata["dx"], periodic=periodic,
                    sigma_threshold=args.sigma_threshold,
                )

            except Exception:
                logger.exception("Cannot process snapshot %d", index)
                failed.append(index)
                continue

            grp = f.create_group(f"snapshot_{index:04d}")
            grp.attrs["n_vortices"] = len(cores)
            grp.attrs["mean_Q"] = float(np.mean(fields.Q_criterion))
            grp.attrs["mean_enstrophy"] = float(np.mean(fields.enstrophy))
            grp.attrs["strain_rate"] = fields.strain_rate
            grp.attrs["rotation_rate"] = fields.rotation_rate

            if cores:
                grp.attrs["max_Q"] = cores[0].peak_Q
                grp.attrs["max_circulation"] = max(c.circulation for c in cores)

                for i, c in enumerate(cores[:20]):
                    c_grp = grp.create_group(f"core_{i:03d}")
                    c_grp.attrs["volume"] = c.volume
                    c_grp.attrs["peak_Q"] = c.peak_Q
                    c_grp.attrs["circulation"] = c.circulation
                    c_grp.attrs["centroid"] = c.centroid

            elapsed = time.time() - t_start
            logger.info(
                f"[{index+1}/{count}] "
                f"vortices={len(cores)}, "
                f"<Q>={np.mean(fields.Q_criterion):.4e}, "
                f"time={elapsed:.1f}s"
            )

            all_stats.append({
                "index": index,
                "n_vortices": len(cores),
                "mean_Q": float(np.mean(fields.Q_criterion)),
            })

        f.attrs["n_processed"] = len(all_stats)
        f.attrs["failed_indices"] = np.asarray(failed, dtype=np.int64)

    summary = {
        **metadata,
        "n_processed": len(all_stats),
        "failed_indices": failed,
        "total_vortices": sum(s["n_vortices"] for s in all_stats),
        "mean_vortices_per_snapshot": (
            float(np.mean([s["n_vortices"] for s in all_stats])) if all_stats else None
        ),
    }
    summary_path = output_dir / f"summary_{args.dataset}_{args.split}.json"
    summary_path.write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n")
    logger.info("Results saved to %s and %s", output_h5, summary_path)
    if failed or not count:
        raise SystemExit(f"Scan incomplete ({len(all_stats)}/{count} snapshots)")


if __name__ == "__main__":
    main()
