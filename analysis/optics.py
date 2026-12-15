"""Appendix A. Optically thin solid, cylindrical quadrature and Gaussian PSF.

All coordinates use minor radius a=1. Clipping rho at zero when R<a
avoids counting overlapping emitting volume twice. The mask then has no hole.
"""
import numpy as np
from scipy.ndimage import gaussian_filter


class Projection:
    def __init__(self, r, m=48, p=96):
        """r=R/a, m quadrature order, p pixels per outer radius."""
        roots, w = np.polynomial.legendre.leggauss(m)
        lo = max(0, r - 1)
        rho = (lo + r + 1 + (r + 1 - lo) * roots[:, None, None]) / 2
        height = np.sqrt(1 - (rho - r)**2)
        self.z = height * roots[None, :, None]
        phi = np.pi * (np.arange(4*m) + .5) / (2*m)
        self.y = rho * np.sin(phi)
        # Constant Jacobian factors cancel in the normalization to unit peak.
        self.weight = height * rho * w[:, None, None] * w[None, :, None]
        self.p = p
        self.scale = p / (r + 1)
        ix = 2*p + rho * np.cos(phi) * self.scale
        self.xi = ix.astype(int)
        self.fx = ix - self.xi

    def image(self, c, f=.4):
        """Rotate about x and bilinearly deposit on a padded detector."""
        if not 0 <= c <= 1 or f < 0:
            raise ValueError("use cos(i) in [0,1] and nonnegative blur")
        size = 4*self.p + 1
        iy = 2*self.p + (self.y*c - self.z*np.sqrt(1-c*c)) * self.scale
        yi = iy.astype(int)
        fy = iy - yi
        img = np.zeros(size**2)
        for i, wx in enumerate([1-self.fx, self.fx]):
            for j, wy in enumerate([1-fy, fy]):
                img += np.bincount(((self.xi+i)*size+yi+j).ravel(),
                                   (self.weight*wx*wy).ravel(), minlength=img.size)
        img = gaussian_filter(img.reshape(size, size), sigma=f*self.p,
                              truncate=4., mode="constant")
        return img / img.max()

    def measure(self, c):
        img = self.image(c)

        def half_width(axis):
            v = img.max(axis=axis)[2*self.p:]
            j = np.nonzero(v >= .5)[0][-1]
            if j + 1 >= len(v):
                raise ValueError("increase detector padding")
            return j + (v[j] - .5) / (v[j] - v[j+1])

        a, b = half_width(0), half_width(1)
        return min(a, b) / max(a, b), img[2*self.p, 2*self.p]

    def fraction(self, threshold=.85):
        """For the three reported cases q increases with cos(i). Check before bisection."""
        q = [self.measure(c)[0] for c in np.linspace(0, 1, 11)]
        if not np.all(np.diff(q) > 0):
            raise ValueError("sampled profile is not increasing")
        if q[0] >= threshold:
            return 1.
        if q[-1] < threshold:
            return 0.
        low, high = 0., 1.
        for _ in range(14):
            mid = (low + high) / 2
            if self.measure(mid)[0] >= threshold:
                high = mid
            else:
                low = mid
        return 1 - (low + high) / 2


def sweep():
    print("m, p, R/a, q(90), q(45), face-on centre/peak, P(q>=0.85)")
    for m, p in [(26, 48), (48, 96)]:
        for r in (.5, 1., 2.):
            view = Projection(r, m, p)
            print(m, p, r, *[f"{v:.6f}" for v in (
                view.measure(0)[0], view.measure(np.sqrt(.5))[0],
                view.measure(1)[1], view.fraction())])


if __name__ == "__main__":
    sweep()
