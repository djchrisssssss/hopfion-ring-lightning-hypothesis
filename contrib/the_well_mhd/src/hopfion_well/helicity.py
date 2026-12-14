"""Magnetic helicity computation for MHD fields on periodic domains.

Implements spectral methods to compute:
- Vector potential A from magnetic field B (Coulomb gauge)
- Magnetic helicity density h(x) = A(x) · B(x)
- Global magnetic helicity H_m = ∫ h(x) d³x

With field units B and length units L, A has units B L, h has units
B² L, and H_m has units B² L⁴. These are dimensional diagnostics.
An arbitrary periodic MHD snapshot does not define an integer Hopf invariant.

References:
    Woltjer (1958) PNAS 44, 489-491
    Moffatt (1969) J. Fluid Mech. 35, 117-129
    Berger & Field (1984) J. Fluid Mech. 147, 133-148
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


@dataclass
class HelicityResult:
    """Result of magnetic helicity computation for a single snapshot."""

    helicity_density: NDArray[np.float64]  # h(x) = A · B, shape (Nx, Ny, Nz)
    global_helicity: float  # H_m = ∫ h(x) d³x
    vector_potential: NDArray[np.float64]  # A(x), shape (3, Nx, Ny, Nz)
    magnetic_field: NDArray[np.float64]  # B(x), shape (3, Nx, Ny, Nz)


_SPATIAL_AXES = (-3, -2, -1)


def _wavevectors(shape: tuple[int, int, int], dx: float, *, derivative: bool):
    """Return broadcastable rFFT wavevectors in radians per length unit.

    A Nyquist frequency on an even axis is its own negative. Its first
    derivative must vanish on the real collocation grid to keep the symbol
    odd under conjugation. Only zero that component, even on mixed modes.
    Keep the original frequencies when assigning modes to radial bins.
    """
    if not np.isfinite(dx) or dx <= 0:
        raise ValueError("dx must be finite and positive")
    nx, ny, nz = shape
    k = [
        2 * np.pi * np.fft.fftfreq(nx, d=dx),
        2 * np.pi * np.fft.fftfreq(ny, d=dx),
        2 * np.pi * np.fft.rfftfreq(nz, d=dx),
    ]
    if derivative:
        for axis, n in zip(k, shape):
            if n % 2 == 0:
                axis[n // 2] = 0.0
    return np.ix_(*k)


def _rfft_weights(nz: int) -> NDArray[np.float64]:
    """Restore omitted partners on the last axis, excluding DC and even Nyquist."""
    weights = np.full(nz // 2 + 1, 2.0)
    weights[0] = 1.0
    if nz % 2 == 0:
        weights[-1] = 1.0
    return weights


def build_k_grid(
    shape: tuple[int, int, int],
    dx: float = 1.0,
) -> tuple[NDArray, NDArray, NDArray, NDArray]:
    """Build the periodic first-derivative grid for a real field.

    Return kx, ky, kz and a safe |k|² denominator with shape
    (Nx, Ny, Nz//2 + 1). Each even-axis Nyquist component is zero.
    Wherever all three components vanish the denominator is set to one.
    """
    kx, ky, kz = _wavevectors(shape, dx, derivative=True)
    k2 = kx**2 + ky**2 + kz**2
    k2[k2 == 0] = 1.0
    return (*np.broadcast_arrays(kx, ky, kz), k2)


def compute_vector_potential(
    B: NDArray[np.float64],
    dx: float = 1.0,
) -> NDArray[np.float64]:
    """Compute vector potential A from magnetic field B in Coulomb gauge.

    Uses spectral method on periodic domain:
        B̂(k) = ik × Â(k)  →  Â(k) = i(k × B̂(k)) / |k|²

    The curl recovers the transverse part of B at resolved modes.
    Set Â = 0 for the mean field (net flux) and other derivative-null
    modes, which cannot be recovered as a periodic curl. The resulting
    potential has zero mean and satisfies ∇·A = 0.

    Args:
        B: Magnetic field, shape (3, Nx, Ny, Nz).
        dx: Grid spacing.

    Returns:
        A: Vector potential, shape (3, Nx, Ny, Nz).
    """
    if B.ndim != 4 or B.shape[0] != 3:
        raise ValueError(f"Expected shape (3, Nx, Ny, Nz), got {B.shape}")
    shape = B.shape[1:]

    kx, ky, kz, k2 = build_k_grid(shape, dx)

    # FFT each component of B
    Bx_hat = np.fft.rfftn(B[0])
    By_hat = np.fft.rfftn(B[1])
    Bz_hat = np.fft.rfftn(B[2])

    # From ik × Â = B̂ and Coulomb gauge k·Â = 0:
    #   Â = i(k × B̂) / |k|²
    # (k × B̂)_x = ky * Bz_hat - kz * By_hat
    # (k × B̂)_y = kz * Bx_hat - kx * Bz_hat
    # (k × B̂)_z = kx * By_hat - ky * Bx_hat
    Ax_hat = 1j * (ky * Bz_hat - kz * By_hat) / k2
    Ay_hat = 1j * (kz * Bx_hat - kx * Bz_hat) / k2
    Az_hat = 1j * (kx * By_hat - ky * Bx_hat) / k2

    return np.stack([
        np.fft.irfftn(component, s=shape, axes=_SPATIAL_AXES)
        for component in (Ax_hat, Ay_hat, Az_hat)
    ])


def compute_helicity_density(
    A: NDArray[np.float64],
    B: NDArray[np.float64],
) -> NDArray[np.float64]:
    """Compute magnetic helicity density h(x) = A(x) · B(x).

    Args:
        A: Vector potential, shape (3, Nx, Ny, Nz).
        B: Magnetic field, shape (3, Nx, Ny, Nz).

    Returns:
        h: Helicity density, shape (Nx, Ny, Nz).
    """
    return np.sum(A * B, axis=0)


def compute_magnetic_helicity(
    B: NDArray[np.float64],
    dx: float = 1.0,
) -> HelicityResult:
    """Compute the Coulomb-gauge density A·B and its volume integral.

    The density is gauge-dependent. For solenoidal, periodic, zero-flux
    fields the integral is gauge-invariant. With net flux this prescription
    reports the helicity of the resolved fluctuations. A·B still includes
    the supplied mean field locally.

    Args:
        B: Magnetic field, shape (3, Nx, Ny, Nz).
        dx: Grid spacing.

    Returns:
        HelicityResult with all computed quantities.
    """
    A = compute_vector_potential(B, dx)
    h = compute_helicity_density(A, B)

    dV = dx**3
    H_m = float(np.sum(h) * dV)

    return HelicityResult(
        helicity_density=h,
        global_helicity=H_m,
        vector_potential=A,
        magnetic_field=B,
    )


def compute_helicity_timeseries(
    B_timeseries: NDArray[np.float64],
    dx: float = 1.0,
) -> dict[str, NDArray]:
    """Compute magnetic helicity over a time series of B-field snapshots.

    Args:
        B_timeseries: Magnetic field time series, shape (T, 3, Nx, Ny, Nz).
        dx: Grid spacing.

    Returns:
        Dictionary with:
            'H_m': Global helicity array, shape (T,)
            'h_rms': RMS helicity density, shape (T,)
    """
    T = B_timeseries.shape[0]
    H_m = np.zeros(T)
    h_rms = np.zeros(T)

    for t in range(T):
        result = compute_magnetic_helicity(B_timeseries[t], dx)
        H_m[t] = result.global_helicity
        h_rms[t] = float(np.sqrt(np.mean(result.helicity_density**2)))

    return {"H_m": H_m, "h_rms": h_rms}


def compute_cross_helicity(
    v: NDArray[np.float64],
    B: NDArray[np.float64],
    dx: float = 1.0,
) -> float:
    """Compute cross-helicity H_c = ∫ v · B d³x.

    Cross-helicity measures alignment between velocity and magnetic field.
    It is an ideal MHD invariant and indicates Alfvénic correlation.

    Args:
        v: Velocity field, shape (3, Nx, Ny, Nz).
        B: Magnetic field, shape (3, Nx, Ny, Nz).
        dx: Grid spacing.

    Returns:
        H_c: Cross-helicity (scalar).
    """
    dV = dx**3
    return float(np.sum(v * B) * dV)


def _helical_modes(
    B: NDArray[np.float64], dx: float
) -> tuple[NDArray, NDArray, NDArray]:
    """Return per-mode energy, signed helical energy difference, and 1/|k|.

    NumPy's forward normalization gives volume averages after summing all
    Fourier partners. The returned half-space arrays still need rFFT weights.
    """
    kx, ky, kz = _wavevectors(B.shape[1:], dx, derivative=True)
    k = np.sqrt(kx**2 + ky**2 + kz**2)
    inv_k = np.divide(1.0, k, out=np.zeros_like(k), where=k > 0)
    bx, by, bz = np.fft.rfftn(B, axes=_SPATIAL_AXES, norm="forward")
    energy = 0.5 * (np.abs(bx)**2 + np.abs(by)**2 + np.abs(bz)**2)

    # Roundoff leakage from pure DC or checkerboard fields can otherwise
    # yield order-one ratios of two vanishing quantities. Use a relative
    # amplitude floor so rescaling the magnetic field leaves ratios intact.
    inv_k[energy <= np.finfo(energy.dtype).eps**2 * energy.max()] = 0.0

    # E⁺ − E⁻ = Re[B̂* · (i k × B̂)] / (2 |k|).
    difference = (
        kx * (by.conj() * bz).imag
        + ky * (bz.conj() * bx).imag
        + kz * (bx.conj() * by).imag
    ) * inv_k
    return energy, difference, inv_k


def compute_fractional_helicity(
    B: NDArray[np.float64],
    dx: float = 1.0,
) -> float:
    """Return the dimensionless signed fraction of the realizability bound.

    For modes with nonzero derivative wavevector, |H_m(k)| ≤ 2 E_B(k)/|k|.
    Divide the summed signed helicity by the sum of these bounds, counting
    both Fourier partners. The fraction lies in [-1, 1] up to roundoff and
    is zero by convention if there are no resolved modes. Mean flux and
    derivative-null checkerboards contribute to neither sum.

    This diagnostic uses no reference field and differs from the relative
    magnetic helicity defined for open magnetic boundaries.
    """
    energy, difference, inv_k = _helical_modes(B, dx)
    weights = _rfft_weights(B.shape[-1]) * inv_k
    bound = np.sum(weights * energy)
    # The common factor 2 and box volume cancel between numerator and bound.
    return float(np.sum(weights * difference) / bound) if bound > 0 else 0.0


def compute_relative_helicity(
    B: NDArray[np.float64],
    dx: float = 1.0,
) -> float:
    """Compatibility alias for compute_fractional_helicity (no reference field)."""
    return compute_fractional_helicity(B, dx)


def verify_divergence_free(
    B: NDArray[np.float64],
    dx: float = 1.0,
) -> float:
    """Verify ∇·B = 0 constraint using spectral method.

    Args:
        B: Magnetic field, shape (3, Nx, Ny, Nz).
        dx: Grid spacing.

    Returns:
        max_div_B: Maximum |∇·B| normalized by max|B|.
    """
    shape = B.shape[1:]
    kx, ky, kz, _ = build_k_grid(shape, dx)

    Bx_hat = np.fft.rfftn(B[0])
    By_hat = np.fft.rfftn(B[1])
    Bz_hat = np.fft.rfftn(B[2])

    div_B_hat = 1j * (kx * Bx_hat + ky * By_hat + kz * Bz_hat)
    div_B = np.fft.irfftn(div_B_hat, s=shape, axes=_SPATIAL_AXES)

    B_max = np.max(np.abs(B))
    return float(np.max(np.abs(div_B)) / B_max) if B_max > 0 else 0.0


def generate_hopf_ranada_field(
    N: int,
    L: float = 2 * np.pi,
    a: float = 1.0,
    project_divfree: bool = True,
) -> NDArray[np.float64]:
    """Sample a localized Hopf-Ranada-like test field on a periodic grid.

    Truncation, periodic projection and amplitude normalization change the
    continuum field. No integer charge or force-free property is assumed.

    Args:
        N: Grid points per dimension.
        L: Domain size.
        a: Hopfion scale parameter.
        project_divfree: If True, project to divergence-free field.

    Returns:
        B: Magnetic field, shape (3, N, N, N).
    """
    dx = L / N
    x = np.linspace(-L / 2, L / 2, N, endpoint=False) + dx / 2
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij")

    r2 = (X**2 + Y**2 + Z**2) / a**2
    denom = (1 + r2) ** 3

    # Hopf-Ranada field components (simplified)
    # Based on Ranada (1989) Lett. Math. Phys. 18, 97-106
    Bx = (2 * (X * Z / a**2 + Y / a)) / denom
    By = (2 * (Y * Z / a**2 - X / a)) / denom
    Bz = (1 - X**2 / a**2 - Y**2 / a**2 + Z**2 / a**2) / denom

    B = np.stack([Bx, By, Bz])

    if project_divfree:
        # Orthogonal projection B̂ − k (k·B̂) / |k|². Where the derivative
        # vanishes, the correction is zero, preserving the mean and nulls.
        kx, ky, kz, k2 = build_k_grid(B.shape[1:], dx)
        B_hat = np.fft.rfftn(B, axes=_SPATIAL_AXES)
        longitudinal = (kx * B_hat[0] + ky * B_hat[1] + kz * B_hat[2]) / k2
        for component, k in zip(B_hat, (kx, ky, kz)):
            component -= k * longitudinal
        B = np.fft.irfftn(B_hat, s=B.shape[1:], axes=_SPATIAL_AXES)

    # Normalize to unit maximum field strength
    B_max = np.max(np.sqrt(B[0]**2 + B[1]**2 + B[2]**2))
    if B_max > 0:
        B /= B_max

    return B


def extract_b_field_from_well(
    sample: dict | NDArray,
    field_name: str = "magnetic_field",
    channel_slice: slice | None = None,
    *,
    field_names: Sequence[str] | None = None,
) -> NDArray[np.float64]:
    """Select B from the first snapshot and return (3, Nx, Ny, Nz).

    For packed channels-last samples pass either the flattened channel names
    from dataset metadata or an explicit slice in x, y, z order. Channel
    counts alone cannot distinguish velocity from magnetic components.
    Direct vector fields can have channels first or last.
    """
    data = sample
    if isinstance(data, dict):
        data = data.get("input_fields", data)
        if isinstance(data, dict):
            data = data[field_name]
            # A named vector is already separated from other fields.
            field_names = None

    if hasattr(data, "detach"):
        data = data.detach().cpu().numpy()
    data = np.asarray(data)
    while data.ndim > 4:
        data = data[0]
    if data.ndim != 4:
        raise ValueError(f"Expected a 3D vector field, got shape {data.shape}")

    if field_names is not None:
        if channel_slice is not None:
            raise ValueError("Pass only one of field_names and channel_slice")
        if len(field_names) != data.shape[-1]:
            raise ValueError("field_names must match the number of channels")
        names = [f"{field_name}_{axis}" for axis in "xyz"]
        if any(field_names.count(name) != 1 for name in names):
            raise ValueError(f"Expected one channel each for {names}")
        data = data[..., [field_names.index(name) for name in names]]
    elif channel_slice is not None:
        data = data[..., channel_slice]
    elif data.shape[-1] != 3 and data.shape[0] == 3:
        return data.astype(np.float64, copy=False)

    if data.shape[-1] != 3:
        raise ValueError(
            f"Expected three magnetic components, got shape {data.shape}. "
            "For packed fields pass field_names or channel_slice."
        )
    return np.moveaxis(data, -1, 0).astype(np.float64, copy=False)
