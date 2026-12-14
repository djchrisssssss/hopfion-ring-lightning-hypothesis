"""Geometry of thresholded helicity density in a fixed gauge.

Local integrals and excursion sets depend on the gauge. The morphology
describes a connected voxel mask only. It cannot establish field-line
linkage. Labeling and tracking do not join opposite box faces.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field

import numpy as np
from numpy.typing import NDArray
from scipy.ndimage import binary_fill_holes
from skimage.measure import euler_number, label, regionprops

# Empirical shape cuts for isotropic voxels, with I1 <= I2 <= I3.
RING_MIN_I3_I2 = 1.4
TUBE_MAX_I1_I2 = 0.35


@dataclass
class TopologicalStructure:
    """A connected region of anomalous helicity density in the chosen gauge."""

    label_id: int
    volume: float  # in grid cells
    centroid: tuple[float, float, float]
    peak_helicity_density: float
    mean_helicity_density: float
    local_helicity: float  # signed ∫_V h(x) d³x, gauge dependent
    eigenvalues: tuple[float, float, float]  # inertia tensor eigenvalues (sorted)
    morphology: str  # "ring", "blob", "tube"
    bbox: tuple[int, ...]  # bounding box


@dataclass
class TrackedStructure:
    """A structure tracked across multiple timesteps."""

    track_id: int
    birth_time: int
    death_time: int
    lifetime: int  # in timesteps
    structures: list[TopologicalStructure] = field(default_factory=list)
    morphology_history: list[str] = field(default_factory=list)

    @property
    def peak_abs_local_helicity(self) -> float:
        return max((abs(s.local_helicity) for s in self.structures), default=0.0)

    @property
    def mean_local_helicity(self) -> float:
        if not self.structures:
            return 0.0
        return float(np.mean([s.local_helicity for s in self.structures]))


def detect_helicity_structures(
    helicity_density: NDArray[np.float64],
    dx: float = 1.0,
    sigma_threshold: float = 3.0,
    min_volume: int = 8,
) -> list[TopologicalStructure]:
    """Detect localized helicity structures via thresholding and labeling.

    Args:
        helicity_density: h(x) = A · B, shape (Nx, Ny, Nz).
        dx: Grid spacing.
        sigma_threshold: Detection threshold in units of standard deviation.
        min_volume: Minimum structure volume in grid cells.

    Returns:
        List of detected TopologicalStructure objects.
    """
    if helicity_density.ndim != 3 or not np.all(np.isfinite(helicity_density)):
        raise ValueError("Expected a finite 3D helicity density")
    if not np.isfinite(dx) or dx <= 0 or not np.isfinite(sigma_threshold) or sigma_threshold < 0:
        raise ValueError("dx must be positive and sigma_threshold nonnegative and finite")

    mu = np.mean(helicity_density)
    sigma = np.std(helicity_density)

    if sigma == 0:
        return []

    # Preserve the sign of excursions so touching opposite tails cannot
    # close a spurious ring or cancel in the component integral.
    cutoff = sigma_threshold * sigma
    tails = (helicity_density > mu + cutoff).astype(np.int8)
    tails[helicity_density < mu - cutoff] = -1
    labeled_array = label(tails, connectivity=1)
    regions = regionprops(labeled_array)

    structures = []
    dV = dx**3

    for region in regions:
        if region.area < min_volume:
            continue

        # Extract helicity values in this region
        coords = region.coords  # (N, 3) array of voxel coordinates
        h_values = helicity_density[coords[:, 0], coords[:, 1], coords[:, 2]]

        eigenvalues = _compute_inertia_eigenvalues(coords)
        morphology = _classify_morphology(eigenvalues, region.image)
        centroid = tuple(float(c) for c in region.centroid)

        structures.append(
            TopologicalStructure(
                label_id=region.label,
                volume=float(region.area),
                centroid=centroid,
                peak_helicity_density=float(np.max(np.abs(h_values))),
                mean_helicity_density=float(np.mean(h_values)),
                local_helicity=float(np.sum(h_values) * dV),
                eigenvalues=tuple(float(e) for e in eigenvalues),
                morphology=morphology,
                bbox=region.bbox,
            )
        )

    structures.sort(key=lambda s: abs(s.local_helicity), reverse=True)
    return structures


def _compute_inertia_eigenvalues(
    coords: NDArray[np.int64],
) -> NDArray[np.float64]:
    """Compute eigenvalues of the inertia tensor for a set of voxel coordinates.

    Args:
        coords: Voxel coordinates, shape (N, 3).

    Returns:
        eigenvalues: Sorted eigenvalues (ascending), shape (3,).
    """
    centered = coords - np.mean(coords, axis=0)
    second_moment = centered.T @ centered
    inertia = np.trace(second_moment) * np.eye(3) - second_moment
    return np.linalg.eigvalsh(inertia)


def _classify_morphology(
    eigenvalues: NDArray[np.float64],
    component: NDArray[np.bool_],
) -> str:
    """Classify a single 6-connected component on a non-wrapping grid.

    Physical moments satisfy I3 <= I1 + I2 <= 2 I2. An oblate ratio
    alone also selects solid disks. Require exactly one through-hole
    and no enclosed cavity for a ring candidate. For a connected mask,
    Euler characteristic = 1 - tunnels + cavities, using the dual
    26-connected background. Tiny perforations can still mimic a ring.
    The fallback "blob" includes disks and ambiguous shapes.
    """
    i1, i2, i3 = eigenvalues
    if i2 <= 0:
        return "blob"
    if i1 / i2 <= TUBE_MAX_I1_I2:
        return "tube"
    if i3 / i2 >= RING_MIN_I3_I2 and euler_number(component, connectivity=1) == 0:
        filled = binary_fill_holes(component, structure=np.ones((3, 3, 3), dtype=bool))
        if np.array_equal(filled, component):
            return "ring"
    return "blob"


def track_structures(
    structures_by_time: list[list[TopologicalStructure]],
    overlap_threshold: float = 0.3,
    max_distance: float = 10.0,
) -> list[TrackedStructure]:
    """Track connected components across timesteps.

    Uses centroid distance and volume ratio for matching.

    Args:
        structures_by_time: List of structure lists, one per timestep.
        overlap_threshold: Minimum volume ratio for matching.
        max_distance: Maximum centroid displacement between frames.

    Returns:
        List of TrackedStructure objects.
    """
    if not structures_by_time:
        return []

    tracks: list[TrackedStructure] = []
    active_tracks: dict[int, TrackedStructure] = {}
    next_track_id = 0

    for t, structures in enumerate(structures_by_time):
        # Try to match each structure to an active track
        matched_track_ids = set()
        unmatched_structures = []

        for struct in structures:
            best_track_id = None
            best_distance = float("inf")

            for track_id, track in active_tracks.items():
                if track_id in matched_track_ids:
                    continue

                last_struct = track.structures[-1]
                dist = np.sqrt(sum(
                    (a - b) ** 2
                    for a, b in zip(struct.centroid, last_struct.centroid)
                ))

                if dist < max_distance and dist < best_distance:
                    # Check volume similarity
                    vol_ratio = min(struct.volume, last_struct.volume) / max(
                        struct.volume, last_struct.volume, 1e-10
                    )
                    if vol_ratio > overlap_threshold:
                        best_track_id = track_id
                        best_distance = dist

            if best_track_id is not None:
                track = active_tracks[best_track_id]
                track.structures.append(struct)
                track.death_time = t
                track.lifetime = t - track.birth_time + 1
                track.morphology_history.append(struct.morphology)
                matched_track_ids.add(best_track_id)
            else:
                unmatched_structures.append(struct)

        for tid in sorted(active_tracks.keys() - matched_track_ids):
            tracks.append(active_tracks.pop(tid))

        # Start new tracks for unmatched structures
        for struct in unmatched_structures:
            track = TrackedStructure(
                track_id=next_track_id,
                birth_time=t,
                death_time=t,
                lifetime=1,
                structures=[struct],
                morphology_history=[struct.morphology],
            )
            active_tracks[next_track_id] = track
            next_track_id += 1

    tracks.extend(active_tracks.values())
    # Sort by lifetime descending
    tracks.sort(key=lambda tr: tr.lifetime, reverse=True)
    return tracks


def compute_structure_statistics(
    tracks: list[TrackedStructure],
) -> dict[str, float | NDArray]:
    """Compute summary statistics for tracked structures.

    Args:
        tracks: List of TrackedStructure objects.

    Returns:
        Dictionary with statistics:
            n_structures: Total number of detected tracks
            n_rings: Number of ring-classified structures
            mean_lifetime: Mean lifetime in timesteps
            max_lifetime: Maximum lifetime
            lifetime_helicity_correlation: Pearson correlation between lifetime and peak |local helicity|
            ring_fraction: Fraction of structures classified as ring
    """
    if not tracks:
        return {
            "n_structures": 0,
            "n_rings": 0,
            "mean_lifetime": 0.0,
            "max_lifetime": 0,
            "lifetime_helicity_correlation": 0.0,
            "ring_fraction": 0.0,
        }

    lifetimes = np.array([t.lifetime for t in tracks])
    peaks = np.array([t.peak_abs_local_helicity for t in tracks])

    # Dominant morphology for each track
    morphologies = []
    for t in tracks:
        if t.morphology_history:
            counts = Counter(t.morphology_history)
            morphologies.append(counts.most_common(1)[0][0])
        else:
            morphologies.append("blob")

    n_rings = sum(1 for m in morphologies if m == "ring")

    # Pearson correlation between lifetime and peak |local helicity|
    if len(lifetimes) > 2 and np.std(lifetimes) > 0 and np.std(peaks) > 0:
        correlation = float(np.corrcoef(lifetimes, peaks)[0, 1])
    else:
        correlation = 0.0

    return {
        "n_structures": len(tracks),
        "n_rings": n_rings,
        "mean_lifetime": float(np.mean(lifetimes)),
        "max_lifetime": int(np.max(lifetimes)),
        "lifetime_helicity_correlation": correlation,
        "ring_fraction": n_rings / len(tracks),
    }
