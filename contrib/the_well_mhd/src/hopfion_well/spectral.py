"""Shell sums for real periodic magnetic fields.

Fourier coefficients use forward normalization. Summing spectra over bins
gives volume averages, with no factor of shell width or box volume. Thus
Σ E_B = ⟨|B|²⟩/2, Σ H_m = H_m/V, Σ H_c = H_c/V and Σ P_h = ⟨(A·B)²⟩.
Wavenumbers are angular frequencies per length unit.

References:
    Moffatt (1978) Magnetic Field Generation in Electrically Conducting Fluids
    Biskamp (2003) Magnetohydrodynamic Turbulence, Ch. 8
    Brandenburg & Subramanian (2005) Phys. Rep. 417, 1-209
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

from .helicity import (
    _SPATIAL_AXES,
    _helical_modes,
    _rfft_weights,
    _wavevectors,
    compute_helicity_density,
    compute_vector_potential,
)


@dataclass
class SpectralAnalysis:
    """Shell sums, with cross helicity set to zero unless velocity is supplied."""

    k_bins: NDArray[np.float64]
    E_B: NDArray[np.float64]
    E_plus: NDArray[np.float64]
    E_minus: NDArray[np.float64]
    H_m_spectrum: NDArray[np.float64]
    H_c_spectrum: NDArray[np.float64]
    P_h: NDArray[np.float64]
    realizability_ratio: NDArray[np.float64]


def compute_shell_spectrum(
    field_hat: NDArray,
    k_mag: NDArray[np.float64],
    n_bins: int | None = None,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Sum a real spectral quantity in radial bins, including the final edge.

    Values from a half-space FFT must already include conjugate weights.
    The final axis length alone cannot distinguish odd and even input sizes.
    """
    if n_bins is None:
        n_bins = k_mag.shape[-1]
    if n_bins < 1:
        raise ValueError("n_bins must be positive")
    k_max = float(k_mag.max())
    if k_max == 0:
        spectrum = np.zeros(n_bins)
        spectrum[0] = np.sum(field_hat.real)
        return np.zeros(n_bins), spectrum

    spectrum, edges = np.histogram(
        k_mag, bins=n_bins, range=(0, k_max), weights=field_hat.real
    )
    return (edges[:-1] + edges[1:]) / 2, spectrum


def _shell_grid(shape: tuple[int, int, int], dx: float) -> NDArray:
    """Physical |k| locates shells even where a Nyquist derivative vanishes."""
    kx, ky, kz = _wavevectors(shape, dx, derivative=False)
    return np.sqrt(kx**2 + ky**2 + kz**2)


def compute_magnetic_energy_spectrum(
    B: NDArray[np.float64],
    dx: float = 1.0,
    n_bins: int | None = None,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Return bin centers and shell energy including mean and Nyquist modes."""
    k_mag = _shell_grid(B.shape[1:], dx)
    B_hat = np.fft.rfftn(B, axes=_SPATIAL_AXES, norm="forward")
    energy = 0.5 * np.sum(np.abs(B_hat)**2, axis=0)
    return compute_shell_spectrum(energy * _rfft_weights(B.shape[-1]), k_mag, n_bins)


def compute_helical_decomposition(
    B: NDArray[np.float64],
    dx: float = 1.0,
    n_bins: int | None = None,
    *,
    v: NDArray[np.float64] | None = None,
) -> SpectralAnalysis:
    """Split magnetic energy by handedness and evaluate the shell bound.

    On resolved transverse modes B̂± = (B̂ ± i k̂ × B̂)/2. Split unpolarized
    energy (longitudinal, DC and derivative-null modes) equally so that
    E⁺ + E⁻ accounts for the full magnetic energy. For nonzero derivative
    wavevectors H_m(k) = 2(E⁺ − E⁻)/|k| and |H_m(k)| ≤ 2 E_B(k)/|k|.
    Modes with zero derivative contribute to neither helicity nor its bound.

    Bin by physical wavenumber. The shell ratio divides the magnitude of the
    signed sum by the sum of modal bounds in the same shell, with zero for
    an empty bound. Supply v to include the cross-helicity spectrum.
    """
    k_mag = _shell_grid(B.shape[1:], dx)
    weights = _rfft_weights(B.shape[-1])

    def shells(values):
        return compute_shell_spectrum(values * weights, k_mag, n_bins)

    energy, difference, inv_k = _helical_modes(B, dx)
    k_bins, E_B = shells(energy)
    _, E_plus = shells(0.5 * (energy + difference))
    _, E_minus = shells(0.5 * (energy - difference))
    _, H_m = shells(2.0 * difference * inv_k)
    _, bound = shells(2.0 * energy * inv_k)
    ratio = np.divide(np.abs(H_m), bound, out=np.zeros_like(bound), where=bound > 0)

    h = compute_helicity_density(compute_vector_potential(B, dx), B)
    _, P_h = shells(np.abs(np.fft.rfftn(h, norm="forward"))**2)
    H_c = np.zeros_like(k_bins)
    if v is not None:
        _, H_c = compute_cross_helicity_spectrum(v, B, dx, n_bins)
    return SpectralAnalysis(
        k_bins=k_bins,
        E_B=E_B,
        E_plus=E_plus,
        E_minus=E_minus,
        H_m_spectrum=H_m,
        H_c_spectrum=H_c,
        P_h=P_h,
        realizability_ratio=ratio,
    )


def compute_cross_helicity_spectrum(
    v: NDArray[np.float64],
    B: NDArray[np.float64],
    dx: float = 1.0,
    n_bins: int | None = None,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Return shell sums of Re(v̂* · B̂), including both Fourier partners."""
    if v.shape != B.shape:
        raise ValueError("Velocity and magnetic field shapes must match")
    k_mag = _shell_grid(B.shape[1:], dx)
    v_hat = np.fft.rfftn(v, axes=_SPATIAL_AXES, norm="forward")
    B_hat = np.fft.rfftn(B, axes=_SPATIAL_AXES, norm="forward")
    H_c = np.sum(v_hat.conj() * B_hat, axis=0).real
    return compute_shell_spectrum(H_c * _rfft_weights(B.shape[-1]), k_mag, n_bins)


def detect_inverse_cascade(
    H_m_spectra: list[NDArray[np.float64]],
    k_bins: NDArray[np.float64],
) -> dict[str, float | bool]:
    """Detect inverse helicity cascade from time series of helicity spectra.

    In an inverse cascade, helicity migrates from small scales (high k)
    to large scales (low k) over time. This is detected by:
    1. Tracking the peak wavenumber k_peak(t) of |H_m(k)|
    2. Measuring the growth rate of large-scale helicity

    Args:
        H_m_spectra: List of H_m(k) arrays, one per timestep.
        k_bins: Wavenumber bin centers.

    Returns:
        Dictionary with:
            cascade_detected: Whether inverse cascade signature is found
            k_peak_trend: Slope of k_peak(t) (negative = inverse cascade)
            large_scale_growth: Growth rate of helicity at k < k_max/4
    """
    if len(H_m_spectra) < 3:
        return {
            "cascade_detected": False,
            "k_peak_trend": 0.0,
            "large_scale_growth": 0.0,
        }

    T = len(H_m_spectra)
    k_peaks = np.zeros(T)
    large_scale_H = np.zeros(T)

    k_quarter = np.max(k_bins) / 4
    large_mask = k_bins < k_quarter

    for t, H_m in enumerate(H_m_spectra):
        abs_H = np.abs(H_m)
        if np.max(abs_H) > 0:
            k_peaks[t] = k_bins[np.argmax(abs_H)]
        large_scale_H[t] = np.sum(np.abs(H_m[large_mask])) if np.any(large_mask) else 0.0

    # Linear fit for k_peak trend
    times = np.arange(T, dtype=float)
    valid = k_peaks > 0
    if np.sum(valid) > 2:
        coeffs = np.polyfit(times[valid], k_peaks[valid], 1)
        k_peak_trend = float(coeffs[0])
    else:
        k_peak_trend = 0.0

    # Large-scale growth rate
    if np.sum(large_scale_H > 0) > 2:
        coeffs = np.polyfit(times, large_scale_H, 1)
        large_scale_growth = float(coeffs[0])
    else:
        large_scale_growth = 0.0

    # Inverse cascade: k_peak decreasing AND large-scale helicity growing
    cascade_detected = k_peak_trend < -0.01 and large_scale_growth > 0

    return {
        "cascade_detected": bool(cascade_detected),
        "k_peak_trend": k_peak_trend,
        "large_scale_growth": large_scale_growth,
    }
