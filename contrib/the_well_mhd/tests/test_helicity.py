"""Tests for magnetic helicity computation module."""

import numpy as np
import pytest

from hopfion_well.helicity import (
    build_k_grid,
    compute_fractional_helicity,
    compute_helicity_timeseries,
    compute_helicity_density,
    extract_b_field_from_well,
    compute_magnetic_helicity,
    compute_vector_potential,
    generate_hopf_ranada_field,
    verify_divergence_free,
    compute_cross_helicity,
    compute_relative_helicity,
)


class TestBuildKGrid:
    def test_shape(self):
        kx, ky, kz, k2 = build_k_grid((16, 16, 16))
        assert kx.shape == (16, 16, 9)  # rfft: N//2 + 1
        assert k2.shape == (16, 16, 9)

    def test_k0_safe(self):
        _, _, _, k2 = build_k_grid((8, 8, 8))
        assert k2[0, 0, 0] == 1.0  # Avoid div-by-zero


class TestVectorPotential:
    def test_uniform_field_zero_helicity(self):
        """Uniform B should give A with zero helicity."""
        N = 16
        B = np.zeros((3, N, N, N))
        B[2] = 1.0  # Uniform Bz

        A = compute_vector_potential(B)
        h = compute_helicity_density(A, B)
        H_m = np.sum(h)

        assert abs(H_m) < 1e-10, f"Uniform field should have zero helicity, got {H_m}"

    def test_coulomb_gauge(self):
        """Vector potential should satisfy Coulomb gauge: ∇·A = 0."""
        N = 16
        B = generate_hopf_ranada_field(N)
        A = compute_vector_potential(B)

        # Check ∇·A via spectral method
        kx, ky, kz, _ = build_k_grid((N, N, N))
        Ax_hat = np.fft.rfftn(A[0])
        Ay_hat = np.fft.rfftn(A[1])
        Az_hat = np.fft.rfftn(A[2])

        div_A_hat = 1j * (kx * Ax_hat + ky * Ay_hat + kz * Az_hat)
        div_A = np.fft.irfftn(div_A_hat, s=(N, N, N), axes=(0, 1, 2))

        assert np.max(np.abs(div_A)) < 1e-10, "Coulomb gauge violated"

    def test_curl_A_equals_B(self):
        """∇ × A should equal B for a divergence-free field."""
        N = 16
        dx = 2 * np.pi / N
        # Use a simple ABC flow (exactly div-free on periodic grid)
        x = np.linspace(0, 2 * np.pi, N, endpoint=False)
        X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
        B = np.stack([
            np.sin(Z) + np.cos(Y),
            np.sin(X) + np.cos(Z),
            np.sin(Y) + np.cos(X),
        ])

        A = compute_vector_potential(B, dx=dx)

        # Compute ∇ × A spectrally
        kx, ky, kz, _ = build_k_grid((N, N, N), dx=dx)
        Ax_hat = np.fft.rfftn(A[0])
        Ay_hat = np.fft.rfftn(A[1])
        Az_hat = np.fft.rfftn(A[2])

        curl_x = np.fft.irfftn(1j * (ky * Az_hat - kz * Ay_hat), s=(N, N, N), axes=(0, 1, 2))
        curl_y = np.fft.irfftn(1j * (kz * Ax_hat - kx * Az_hat), s=(N, N, N), axes=(0, 1, 2))
        curl_z = np.fft.irfftn(1j * (kx * Ay_hat - ky * Ax_hat), s=(N, N, N), axes=(0, 1, 2))

        curl_A = np.stack([curl_x, curl_y, curl_z])

        err = np.max(np.abs(curl_A - B)) / np.max(np.abs(B))
        assert err < 1e-6, f"∇×A ≠ B, relative error: {err}"


class TestMagneticHelicity:
    def test_hopf_ranada_nonzero_helicity(self):
        """Hopf-Ranada field should have non-zero helicity."""
        N = 32
        B = generate_hopf_ranada_field(N)
        result = compute_magnetic_helicity(B)

        assert abs(result.global_helicity) > 1e-10, \
            f"Hopf-Ranada field should have non-zero H_m, got {result.global_helicity}"

    def test_zero_field_zero_helicity(self):
        """Zero field should give zero helicity."""
        N = 8
        B = np.zeros((3, N, N, N))
        result = compute_magnetic_helicity(B)

        assert result.global_helicity == 0.0
        assert compute_fractional_helicity(B) == 0.0

    def test_helicity_density_shape(self):
        N = 16
        B = generate_hopf_ranada_field(N)
        result = compute_magnetic_helicity(B)

        assert result.helicity_density.shape == (N, N, N)
        assert result.vector_potential.shape == (3, N, N, N)


class TestDivergenceFree:
    @pytest.mark.parametrize("N", [15, 16, 32, 33])
    def test_projection_removes_divergence(self, N):
        dx = 2 * np.pi / N
        raw = generate_hopf_ranada_field(N, project_divfree=False)
        projected = generate_hopf_ranada_field(N)
        assert verify_divergence_free(raw, dx) > 1e-4
        assert verify_divergence_free(projected, dx) < 1e-12
        # The projection preserves transverse modes up to peak normalization.
        potential = compute_vector_potential(raw, dx)
        projected_potential = compute_vector_potential(projected, dx)
        np.testing.assert_allclose(
            potential / np.linalg.norm(potential),
            projected_potential / np.linalg.norm(projected_potential),
            atol=1e-14,
        )


class TestCrossHelicity:
    def test_aligned_fields(self):
        """Perfectly aligned v and B should have maximum cross-helicity."""
        N = 8
        B = np.random.randn(3, N, N, N)
        v = B.copy()  # v ∥ B

        H_c = compute_cross_helicity(v, B)
        assert H_c > 0, "Aligned fields should have positive cross-helicity"

    def test_orthogonal_fields(self):
        """Orthogonal v and B should have zero cross-helicity."""
        N = 8
        B = np.zeros((3, N, N, N))
        B[0] = 1.0
        v = np.zeros((3, N, N, N))
        v[1] = 1.0

        H_c = compute_cross_helicity(v, B)
        assert abs(H_c) < 1e-10


def circular_wave(n, sign=1, mode=1):
    """A periodic curl eigenfunction with eigenvalue sign * mode on [0, 2π)³."""
    z = np.broadcast_to(2 * np.pi * mode * np.arange(n) / n, (n, n, n))
    return np.stack([np.cos(z), -sign * np.sin(z), np.zeros_like(z)])


class TestFractionalHelicity:
    @pytest.mark.parametrize("n,mode", [(16, 2), (15, 7)])
    @pytest.mark.parametrize("sign", [-1, 1])
    def test_circular_wave(self, n, mode, sign):
        B = circular_wave(n, sign, mode)
        dx = 2 * np.pi / n
        result = compute_magnetic_helicity(B, dx)
        np.testing.assert_allclose(result.vector_potential, sign * B / mode, atol=1e-13)
        assert result.global_helicity == pytest.approx(sign * (2 * np.pi)**3 / mode)
        assert compute_fractional_helicity(B, dx) == pytest.approx(sign)
        assert compute_relative_helicity(B, dx) == compute_fractional_helicity(B, dx)

    @pytest.mark.parametrize("n", [15, 16])
    def test_two_axes_rotation_and_rescaling(self, n):
        # Positive z-wave of energy 1/2, negative x-wave of energy 2.
        # The rFFT omits a partner of the former only.
        positive = circular_wave(n)
        negative = circular_wave(n, sign=-1)[[2, 0, 1]].transpose(0, 3, 1, 2)
        B = positive + 2 * negative
        rotated = B[[2, 0, 1]].transpose(0, 3, 1, 2)
        for field in (B, rotated, 1e-18 * B, -4 * B, B + 7):
            assert compute_fractional_helicity(field, dx=0.125) == pytest.approx(-3 / 5)

    def test_dimensional_timeseries(self):
        n = 12
        B = circular_wave(n)
        dx = 2 * np.pi / n
        series = compute_helicity_timeseries(np.stack([B, -3 * B]), dx)
        assert set(series) == {"H_m", "h_rms"}
        np.testing.assert_allclose(series["H_m"], (2 * np.pi)**3 * np.array([1, 9]))
        np.testing.assert_allclose(series["h_rms"], [1, 9])
        assert compute_magnetic_helicity(B, 2 * dx).global_helicity == pytest.approx(
            16 * series["H_m"][0]
        )

    def test_mixed_nyquist_plane(self):
        n = 16
        dx = 2 * np.pi / n
        alternate = (-1.0)**np.arange(n)[:, None, None]
        B = circular_wave(n) * alternate
        # d/dx is zero on the Nyquist plane, d/dz is still resolved.
        np.testing.assert_allclose(compute_vector_potential(B, dx), B, atol=1e-13)
        assert compute_fractional_helicity(B, dx) == pytest.approx(1)
        assert verify_divergence_free(B, dx) < 1e-12

    def test_derivative_nulls(self):
        n = 8
        B = np.full((3, n, n, n), 2.0)
        B[0] += (-1.0)**np.arange(n)
        assert compute_fractional_helicity(B) == 0.0
        np.testing.assert_allclose(compute_vector_potential(B), 0.0)


class TestFieldExtraction:
    def test_packed_channels_need_metadata_or_slice(self):
        packed = np.broadcast_to(np.arange(7), (1, 4, 5, 6, 7))
        sample = {"input_fields": packed}
        with pytest.raises(ValueError, match="field_names"):
            extract_b_field_from_well(sample)
        names = ["density", "magnetic_field_x", "magnetic_field_y", "magnetic_field_z",
                 "velocity_x", "velocity_y", "velocity_z"]
        B = extract_b_field_from_well(sample, field_names=names)
        assert B.shape == (3, 4, 5, 6)
        np.testing.assert_array_equal(B[:, 0, 0, 0], [1, 2, 3])
        np.testing.assert_array_equal(B, extract_b_field_from_well(sample, channel_slice=slice(1, 4)))
        order = [0, 4, 5, 6, 2, 1, 3]
        reordered = extract_b_field_from_well(
            packed[..., order], field_names=[names[i] for i in order]
        )
        np.testing.assert_array_equal(reordered, B)
        with pytest.raises(ValueError, match="one channel"):
            extract_b_field_from_well(sample, field_names=["density"] * 7)

    def test_named_vector_and_direct_field(self):
        B = circular_wave(8)
        sample = {"input_fields": {"magnetic_field": np.moveaxis(B, 0, -1)}}
        np.testing.assert_array_equal(extract_b_field_from_well(sample), B)
        np.testing.assert_array_equal(extract_b_field_from_well(B), B)
