"""Adaptive Mathematics registry operators (research prototype, NumPy/SciPy)."""
import math
from dataclasses import dataclass
import numpy as np
from scipy.optimize import brentq


def _finite(x):
    x = float(x)
    if not math.isfinite(x):
        raise ValueError('finite scalar required')
    return x


def pi_a(J, r):
    """Matrix Adaptive Pi in parallel orthonormal transverse frames."""
    r = _finite(r)
    J = np.asarray(J, dtype=float)
    if r <= 0 or J.ndim != 2 or J.shape[0] != J.shape[1] or not J.size or not np.isfinite(J).all():
        raise ValueError('positive radius and finite square Jacobi matrix required')
    return math.pi * (J / r)


def gram(Pi):
    """Normalized angular Gram matrix B_a; may be singular at a caustic."""
    A = np.asarray(Pi, dtype=float) / math.pi
    if A.ndim != 2 or A.shape[0] != A.shape[1] or not A.size or not np.isfinite(A).all():
        raise ValueError('finite square matrix required')
    return A.T @ A


def scale_shape(B):
    """Return rho_a, Sigma_a for SPD B in an orthonormal reference basis."""
    B = np.asarray(B, dtype=float)
    if B.ndim != 2 or B.shape[0] != B.shape[1] or not B.size or not np.isfinite(B).all() or not np.allclose(B, B.T, rtol=1e-12, atol=0):
        raise ValueError('finite symmetric matrix required')
    B = (B + B.T) / 2
    try:
        C = np.linalg.cholesky(B)
    except np.linalg.LinAlgError as exc:
        raise ValueError('positive definite matrix required') from exc
    rho = math.exp(float(np.mean(np.log(np.diag(C)))))
    return rho, (B / rho) / rho


@dataclass(frozen=True)
class Geometry:
    """Caller supplies strictly increasing V on [0, limit], and dV/dr.

    The endpoint is excluded from the inverse domain. L is a reference length.
    Monotonicity of an arbitrary callback is an assumption, not certified.
    """
    n: int
    volume: object
    slope: object
    limit: float
    L: float = 1.0

    def __post_init__(self):
        if type(self.n) is not int or not 2 <= self.n <= 16 or _finite(self.limit) <= 0 or _finite(self.L) <= 0:
            raise ValueError('dimension 2..16 and positive finite limit and L required')
        if self.volume(0) != 0 or _finite(self.volume(self.limit)) <= 0:
            raise ValueError('volume must start at zero and end positive')

    @property
    def omega(self):
        return math.pi ** (self.n / 2) / math.gamma(1 + self.n / 2)

    def encode(self, r):
        r = _finite(r)
        if not 0 <= r < self.limit:
            raise ValueError('outside radius domain')
        v = _finite(self.volume(r))
        if v < 0:
            raise ValueError('negative volume')
        return (v / self.omega) ** (1 / self.n) / self.L

    def root(self, v):
        v = _finite(v)
        if not 0 <= v < self.volume(self.limit):
            raise ValueError('outside volume domain')
        if v == 0:
            return 0.0
        r = brentq(lambda r: self.volume(r) / v - 1, 0, self.limit,
                   xtol=5e-324, rtol=1e-14, maxiter=256)
        if not 0 < r < self.limit:
            raise ValueError('inverse indistinguishable from domain endpoint')
        return r

    def decode(self, q):
        q = _finite(q)
        if q < 0:
            raise ValueError('negative volume coordinate')
        return self.root(self.omega * (self.L * q) ** self.n)

    def add(self, a, b):
        return self.decode(self.encode(a) + self.encode(b))

    def multiply(self, a, b):
        return self.decode(self.encode(a) * self.encode(b))

    def transfer(self, r, target):
        return target.decode(self.encode(r))

    def derivative(self, r, du_dr):
        q = self.L * self.encode(r)
        if q <= 0:
            raise ValueError('center derivative requires an analytic limit')
        dq_dr = _finite(self.slope(r)) / (self.n * self.omega * q ** (self.n - 1))
        if dq_dr <= 0:
            raise ValueError('positive coordinate slope required')
        return _finite(du_dr) / dq_dr


def flat(n, limit=100.0, L=1.0):
    if type(n) is not int or not 2 <= n <= 16:
        raise ValueError('dimension 2..16 required')
    w = math.pi ** (n / 2) / math.gamma(1 + n / 2)
    return Geometry(n, lambda r: w * r**n, lambda r: n * w * r**(n-1), limit, L)


def surface(k, limit=None, L=1.0):
    """Constant Gaussian curvature disk, restricted to an open radial domain."""
    k = _finite(k)
    if k == 0:
        return flat(2, 100.0 if limit is None else limit, L)
    a = math.sqrt(abs(k))
    cap = math.pi / a if k > 0 else 20 / a
    limit = cap if limit is None else _finite(limit)
    if k > 0 and limit > cap:
        raise ValueError('outside first antipode')
    s = math.sin if k > 0 else math.sinh
    return Geometry(2, lambda r: math.pi * (2 * s(a*r/2) / a)**2,
                    lambda r: 2 * math.pi * s(a*r) / a, limit, L)


def blind_space(D, rtol=1e-12):
    """Numerical kernel basis (columns) and rank; coordinates fixed by caller."""
    D = np.asarray(D, dtype=float)
    rtol = _finite(rtol)
    if D.ndim != 2 or not D.size or not np.isfinite(D).all() or not 0 < rtol < 1:
        raise ValueError('finite nonempty matrix and relative tolerance in (0,1) required')
    _, s, vh = np.linalg.svd(D, full_matrices=True)
    rank = int(np.sum(s > rtol * s[0]))
    return vh[rank:].T, rank


def phase_resolved_root(magnitude, lifted_phase):
    """Ordinary complex root for a supplied continuous phase lift; no unwrapping."""
    magnitude, lifted_phase = _finite(magnitude), _finite(lifted_phase)
    if magnitude <= 0:
        raise ValueError('positive magnitude required')
    return math.sqrt(magnitude) * complex(math.cos(lifted_phase/2), math.sin(lifted_phase/2))
