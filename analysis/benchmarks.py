"""SI reference cases for the v0.9 manuscript. No measured plasma inputs."""
from math import cos, log, pi, sin, sqrt

MU0 = 4e-7 * pi
RADIUS = 0.125
VOLUME = 4 * pi * RADIUS**3 / 3
LENGTH = 0.10
DENSITY = 101325 * 0.029 / (8.314 * 4200)
# Rounded comparison inputs, separate from the approximate ionization calculation.
CONDUCTIVITY = {3000: 0.41, 4200: 7.2, 6000: 390., 10000: 3e3, 20000: 1e4}


def diffusion_time(sigma, length=LENGTH):
    return MU0 * sigma * length**2


def scales(field, *, sigma=7.2, density=DENSITY, length=LENGTH):
    """Use total density. S is a time ratio, not a proof of relaxation."""
    va = field / sqrt(MU0 * density)
    transit = length / va
    return va, transit, diffusion_time(sigma, length) / transit


def magnetic_energy(b_rms, volume=VOLUME):
    return volume * b_rms**2 / (2 * MU0)


def aligned_dipole(distance, fraction, b_ref=0.05):
    """Axial field for a prescribed polar surface component, outside the sphere."""
    if distance < RADIUS or not 0 <= fraction <= 1:
        raise ValueError("require exterior distance and fraction in [0,1]")
    return b_ref * fraction * (RADIUS / distance)**3


def geomagnetic_scale():
    axial = 50e-6 * pi * 0.15**2
    azimuthal = MU0 * 30000 / (2 * pi) * 0.30 * log(10)
    return 2 * axial * azimuthal


def linking_number(offset=1., n=96, orientation=1):
    """Gauss integral for two oriented circles. The xy circle has radius 1.
    The xz circle of radius 1 is centered at x=offset. Avoid intersecting curves.
    Trapezoidal quadrature on a periodic grid, including analytic tangents.
    """
    if offset in (0, 2, -2) or n < 4 or orientation not in (-1, 1):
        raise ValueError("need disjoint circles, n >= 4 and orientation +/-1")
    dt = 2 * pi / n
    samples = [(cos(i * dt), sin(i * dt)) for i in range(n)]
    result = 0.
    for x, y in samples:
        for c, s in samples:
            dx = x - offset - c
            # r1' x r2' = (x*c, y*c, x*s), r1-r2 = (dx,y,-s)
            result += (x*c*dx + y*y*c - x*s*s) / (dx*dx + y*y + s*s)**1.5
    return orientation * result * dt**2 / (4 * pi)


def report():
    print("T [K]   conductivity [S/m]    diffusion [s]     5 s / diffusion")
    for temp, sigma in CONDUCTIVITY.items():
        tau = diffusion_time(sigma)
        print(f"{temp:5} {sigma:20g} {tau:16.5g} {5/tau:18.5g}")
    print("4200 K    B [mT]   v_A [m/s]   transit [us]    S         energy [J]")
    for mt in (10, 50, 100):
        va, transit, ratio = scales(mt / 1000)
        print(f"{mt:15} {va:12.4g} {transit*1e6:14.5g} {ratio:10.4g} {magnetic_energy(mt/1000):12.5g}")
    print("S=1 at 100 mT, fixed density, sigma [S/m]", 7.2 / scales(.1)[2])
    print("Geomagnetic scale [Wb^2]", geomagnetic_scale())
    for frac in (1, .01, 0):
        print("fraction, 1 m [uT], 10 m [nT]", frac,
              aligned_dipole(1, frac)*1e6, aligned_dipole(10, frac)*1e9)
    for d in (1, 3):
        print("Gauss integral, offset", d, ":", linking_number(d))


if __name__ == "__main__":
    report()
