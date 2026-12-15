from math import pi, sqrt

import pytest
from benchmarks import (CONDUCTIVITY, aligned_dipole, diffusion_time, geomagnetic_scale,
                        linking_number, magnetic_energy, scales)
from optics import Projection


def test_hopf_link_and_unlinked_control():
    for n in (32, 64, 96):
        assert linking_number(1, n) == pytest.approx(-1, abs=1e-7)
        assert linking_number(1, n, -1) == pytest.approx(1, abs=1e-7)
        assert abs(linking_number(3, n)) < 1e-7
    with pytest.raises(ValueError):
        linking_number(2)


def test_magnetic_energy_and_helicity_proxy():
    assert [magnetic_energy(b) for b in (.01, .05, .10)] == pytest.approx(
        [.32552, 8.138, 32.552], rel=1e-5)
    assert (.05*pi*.125**2)**2 / geomagnetic_scale() == pytest.approx(206, abs=.5)


def test_diffusion_and_transit_times():
    assert [diffusion_time(s) for s in CONDUCTIVITY.values()] == pytest.approx(
        [5.15e-9, 9.05e-8, 4.90e-6, 3.77e-5, 1.26e-4], rel=.003, abs=0)
    assert diffusion_time(7.2, .2) == pytest.approx(4 * diffusion_time(7.2), abs=1e-14)
    for b, tau_us, ratio in [(.01, 3252, 2.78e-5), (.05, 650, 1.39e-4), (.1, 325, 2.78e-4)]:
        va, transit, s = scales(b)
        assert transit*1e6 == pytest.approx(tau_us, abs=.5)
        assert s == pytest.approx(ratio, rel=.002)
        assert va*.1*4*pi*1e-7*7.2 == pytest.approx(s)
    assert 7.2 / scales(.1)[2] == pytest.approx(25900, rel=.002)


def test_instrument_geometry():
    assert aligned_dipole(1, 1)*1e6 == pytest.approx(97.65625)
    assert aligned_dipole(10, .01)*1e9 == pytest.approx(.9765625)
    assert aligned_dipole(1, 0) == 0
    assert 5e-6 / aligned_dipole(1, 1) == pytest.approx(.0512)
    with pytest.raises(ValueError):
        aligned_dipole(0, 1)


@pytest.mark.parametrize("r,q90,q45,center,fraction", [
    (.5, .814, .898, 1., .523), (1., .704, .840, 1., .271), (2., .562, .785, .9515, .202),
])
def test_orientation_and_resolution(r, q90, q45, center, fraction):
    coarse = Projection(r, 26, 48)
    fine = Projection(r, 48, 96)
    assert fine.measure(0)[0] == pytest.approx(q90, abs=.0005)
    assert fine.measure(sqrt(.5))[0] == pytest.approx(q45, abs=.0005)
    assert fine.measure(1)[1] == pytest.approx(center, abs=.0005)
    value = fine.fraction()
    assert value == pytest.approx(fraction, abs=.0005)
    assert abs(value - coarse.fraction()) < .001


def test_reynolds_examples_use_manuscript_conductivities(capsys):
    import self_consistency

    self_consistency.main()
    report = capsys.readouterr().out
    for temperature in (4200, 20000):
        sigma = CONDUCTIVITY[temperature]
        rm = 300 * diffusion_time(sigma) / .1
        assert f"Rm (v = 300 m/s, L = 0.1 m, sigma = {sigma:g} S/m) = {rm:.2e}" in report
