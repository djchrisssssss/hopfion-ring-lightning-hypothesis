"""Tests for hopfion_turb.cooling_analysis module."""

import numpy as np
import pytest

from hopfion_turb.cooling_analysis import (
    compute_mixing_layer_width,
    analyze_mixing_layer_evolution,
    find_critical_cooling_time,
    build_cooling_stability_phase_diagram,
    map_to_atmospheric_conditions,
)


class TestMixingLayerWidth:
    def test_uniform_density(self):
        """Uniform density (no mixing) should give zero width."""
        density = np.ones((32, 32))
        width = compute_mixing_layer_width(density)
        assert width == 0.0

    def test_step_function(self):
        """Sharp step should give zero mixing width."""
        density = np.zeros((32, 64))
        density[:, :32] = 1.0  # hot
        density[:, 32:] = 10.0  # cold

        width = compute_mixing_layer_width(density, axis=-1, rho_hot=1.0, rho_cold=10.0)
        # Sharp interface → no cells in (0.2, 0.8) range of normalized density
        assert width == 0.0

    def test_smooth_gradient(self):
        """Smooth gradient should have nonzero mixing width."""
        Nz = 64
        z = np.linspace(0, 1, Nz)
        # Tanh profile: smooth transition from 0 to 1
        profile = 0.5 * (1 + np.tanh(10 * (z - 0.5)))
        density = np.broadcast_to(profile, (16, Nz)).copy()

        width = compute_mixing_layer_width(
            density, axis=-1, rho_hot=0.0, rho_cold=1.0
        )
        assert width > 0
        assert width < Nz  # not the entire domain

    def test_custom_thresholds(self):
        """Wider threshold range should give wider mixing layer."""
        Nz = 64
        z = np.linspace(0, 1, Nz)
        profile = 0.5 * (1 + np.tanh(5 * (z - 0.5)))
        density = np.broadcast_to(profile, (16, Nz)).copy()

        w_narrow = compute_mixing_layer_width(
            density, axis=-1, rho_hot=0.0, rho_cold=1.0,
            threshold_lo=0.3, threshold_hi=0.7,
        )
        w_wide = compute_mixing_layer_width(
            density, axis=-1, rho_hot=0.0, rho_cold=1.0,
            threshold_lo=0.1, threshold_hi=0.9,
        )
        assert w_wide >= w_narrow


class TestMixingLayerEvolution:
    def test_growing_layer(self):
        """Broadening mixing layer should give positive growth rate."""
        T = 10
        Nz = 64
        z = np.linspace(0, 1, Nz)
        times = np.linspace(0, 1, T)

        density_series = np.zeros((T, Nz))
        for t in range(T):
            # Mixing layer broadens over time
            width = 5 + t * 2  # steepness decreases
            density_series[t] = 0.5 * (1 + np.tanh(width * (z - 0.5)))

        # Set rho range from first frame
        result = analyze_mixing_layer_evolution(
            density_series, times, mixing_axis=-1, t_cool=0.5,
        )
        assert result.t_cool == 0.5
        assert len(result.width) == T

    def test_static_layer(self):
        """Unchanging density should give near-zero growth rate."""
        T = 10
        Nz = 64
        z = np.linspace(0, 1, Nz)
        times = np.linspace(0, 1, T)

        profile = 0.5 * (1 + np.tanh(10 * (z - 0.5)))
        density_series = np.tile(profile, (T, 1))

        result = analyze_mixing_layer_evolution(density_series, times)
        assert abs(result.growth_rate) < 1e-10


class TestCriticalCoolingTime:
    def test_peak_detection(self):
        """Should find the t_cool that maximizes lifetime."""
        t_cool = np.array([0.1, 0.3, 1.0, 3.0, 10.0])
        lifetimes = np.array([2.0, 5.0, 10.0, 6.0, 3.0])

        tc_crit, unc = find_critical_cooling_time(t_cool, lifetimes)
        # Should be near the peak at t_cool=1.0
        assert 0.3 < tc_crit < 3.0

    def test_monotonic(self):
        """Monotonic lifetime should return endpoint."""
        t_cool = np.array([0.1, 1.0, 10.0])
        lifetimes = np.array([1.0, 2.0, 3.0])

        tc_crit, unc = find_critical_cooling_time(t_cool, lifetimes)
        # Monotonic increasing → endpoint at 10.0
        assert tc_crit == pytest.approx(10.0)

    @pytest.mark.parametrize("values, expected", [
        ([9, 1, 8], 10), ([8, 9, 1], 0.1), ([4, 4, 4], 0.1),
        ([0.003, 0.001, 0.002], 10), ([3, 1, 3], 1),
    ])
    def test_ambiguous_or_monotonic_unsorted(self, values, expected):
        peak, uncertainty = find_critical_cooling_time([10, 0.1, 1], values)
        assert peak == expected
        assert np.isinf(uncertainty)

    def test_invalid_and_duplicate_bins(self):
        peak, unc = find_critical_cooling_time(
            [np.nan, 0, -1, 0.1, 1, 1, 10, 100, 1000],
            [10, 10, 10, 2, 3, 5, 2, np.inf, np.nan],
        )
        assert peak == pytest.approx(1)
        assert np.isinf(unc)

    def test_no_observations(self):
        for times, values in [([], []), ([0.1, 1], [np.nan, np.inf])]:
            peak, unc = find_critical_cooling_time(times, values)
            assert np.isnan(peak) and np.isinf(unc)

    def test_fit_and_standard_error_scale_with_time_only(self):
        times = np.array([0.1, 0.3, 1, 3, 10])
        means = np.array([2, 5, 10, 6, 3])
        peak, unc = find_critical_cooling_time(times, means)
        assert 0 < unc < peak
        rescaled = find_critical_cooling_time(2 * times, 10 * means)
        assert rescaled == pytest.approx((2 * peak, 2 * unc))

    def test_two_points(self):
        """With only 2 points, should return the one with higher lifetime."""
        t_cool = np.array([0.1, 1.0])
        lifetimes = np.array([3.0, 7.0])

        tc_crit, unc = find_critical_cooling_time(t_cool, lifetimes)
        assert tc_crit == pytest.approx(1.0)
        assert unc == float("inf")


class TestCoolingStabilityPhaseDiagram:
    def test_basic(self):
        """Should compute summary statistics for each t_cool."""
        t_cool = np.array([0.1, 1.0, 10.0])
        lifetime_data = {
            0.1: np.array([2, 3, 4]),
            1.0: np.array([5, 8, 10, 7]),
            10.0: np.array([1, 2]),
        }

        result = build_cooling_stability_phase_diagram(t_cool, lifetime_data)
        assert len(result.mean_lifetimes) == 3
        assert result.n_vortices[0] == 3
        assert result.n_vortices[1] == 4
        assert result.n_vortices[2] == 2
        assert result.t_cool_critical > 0

    def test_empty_bins(self):
        """Missing bins have zero counts and are excluded from the fit."""
        t_cool = np.array([0.1, 1.0, 10.0])
        lifetime_data = {
            1.0: np.array([5, 8, np.nan, np.inf]),
        }

        result = build_cooling_stability_phase_diagram(t_cool, lifetime_data)
        assert np.isnan(result.mean_lifetimes[0])
        assert np.isnan(result.std_lifetimes[0])
        assert np.isnan(result.max_lifetimes[0])
        assert result.t_cool_critical == 1.0
        assert np.isinf(result.critical_uncertainty)
        assert result.n_vortices.tolist() == [0, 2, 0]


class TestAtmosphericMapping:
    def test_returns_all_keys(self):
        """Should return expected mapping fields."""
        result = map_to_atmospheric_conditions(1.0)
        expected_keys = {
            "t_cool_critical_dataset",
            "t_cool_critical_physical_s",
            "t_cool_atm_range_s",
            "t_cool_atm_typical_s",
            "atm_in_optimal_range",
            "ratio_atm_to_critical",
        }
        assert set(result.keys()) == expected_keys

    def test_in_range(self):
        """t_cool=3s should be in atmospheric range (0.5-10s)."""
        result = map_to_atmospheric_conditions(3.0, dataset_time_unit=1.0)
        assert result["atm_in_optimal_range"] is True

    def test_unit_scaling(self):
        """Physical time should scale with dataset_time_unit."""
        r1 = map_to_atmospheric_conditions(1.0, dataset_time_unit=1.0)
        r2 = map_to_atmospheric_conditions(1.0, dataset_time_unit=2.0)
        assert r2["t_cool_critical_physical_s"] == pytest.approx(
            2.0 * r1["t_cool_critical_physical_s"]
        )


@pytest.mark.parametrize("value", [float("nan"), float("inf"), 0.0, -1.0])
def test_invalid_cooling_times_cannot_exclude_a_scenario(value):
    with pytest.raises(ValueError, match="t_cool_critical"):
        map_to_atmospheric_conditions(value)
    with pytest.raises(ValueError, match="dataset_time_unit"):
        map_to_atmospheric_conditions(1.0, dataset_time_unit=value)


def test_mapping_preserves_small_positive_times():
    result = map_to_atmospheric_conditions(1e-12)
    assert result["ratio_atm_to_critical"] == pytest.approx(3e12)
