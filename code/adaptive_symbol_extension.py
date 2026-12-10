"""Research operators for orientation, deformation rates and Curve Memory.
Pi and dPi are in fixed/parallel orthonormal transverse frames.
"""
import math
from dataclasses import dataclass
from functools import lru_cache
import numpy as np


def orientation(Pi, rtol=1e-10):
    """Return rho_a, O_a, Sigma_a, P_a via the right polar factorization."""
    A = np.asarray(Pi, dtype=float) / math.pi
    if (A.ndim != 2 or not A.size or A.shape[0] != A.shape[1]
            or not np.isfinite(A).all() or not 0 < rtol < 1):
        raise ValueError('finite square Pi and relative tolerance required')
    U, s, Vt = np.linalg.svd(A)
    if s[0] == 0 or s[-1] <= rtol*s[0]:
        raise ValueError('singular or ill-conditioned Pi')
    rho = math.exp(float(np.mean(np.log(s))))
    O = U @ Vt
    Sigma = (Vt.T * (s/rho)**2) @ Vt
    return rho, O, Sigma, int(np.linalg.slogdet(O)[0])


def deformation_rates(Pi, dPi, rtol=1e-10):
    """Return H_a, S_a, spin: expansion, symmetric shear, skew rate.

    Derivatives must use the same parallel frames and propagation parameter.
    These are rates of normalized Pi, not raw Jacobi expansion.
    """
    orientation(Pi, rtol)
    A, D = np.asarray(Pi, float), np.asarray(dPi, float)
    if D.shape != A.shape or not np.isfinite(D).all():
        raise ValueError('finite matching derivative required')
    L = np.linalg.solve(A.T, D.T).T
    H = float(np.trace(L)/len(A))
    shear = (L+L.T)/2-H*np.eye(len(A))
    spin = (L-L.T)/2
    return H, shear, spin


@dataclass(frozen=True)
class MemoryPlan:
    start: int
    stop: int
    bytes: int
    children: tuple = ()


def memory_cost(n, epsilon, serialized_bytes, split_bytes=0):
    """Minimum actual byte cost over a fixed binary midpoint tree.

    Callback (start, stop, epsilon) returns total standalone leaf bytes,
    or None if it cannot meet the tolerance. split_bytes includes all
    per-branch metadata. Shared dictionaries/global headers are excluded
    unless charged by the caller. The callback must be deterministic.
    """
    epsilon = float(epsilon)
    if (type(n) is not int or not 1 <= n <= 4096 or
            not math.isfinite(epsilon) or epsilon < 0 or
            type(split_bytes) is not int or split_bytes < 0):
        raise ValueError('bounded interval count, tolerance and overhead required')

    @lru_cache(None)
    def solve(i, j):
        cost = serialized_bytes(i, j, epsilon)
        if cost is not None and (type(cost) is not int or cost < 0):
            raise ValueError('byte count must be a nonnegative integer or None')
        best = None if cost is None else MemoryPlan(i, j, cost)
        if j-i > 1:
            k = (i+j)//2
            left, right = solve(i,k), solve(k,j)
            if left is not None and right is not None:
                split = left.bytes+right.bytes+split_bytes
                if best is None or split < best.bytes:
                    best = MemoryPlan(i,j,split,(left,right))
        return best

    best = solve(0,n)
    if best is None:
        raise ValueError('no feasible encoding in midpoint tree')
    return best


def memory_uncertainty(M4, h):
    """Hermite cubic interpolation error bound for exact endpoint jets.

    M4 must bound the norm of the fourth derivative throughout the interval.
    Does not bound endpoint errors, quantization or floating point error.
    """
    M4, h = float(M4), float(h)
    if not all(math.isfinite(x) and x >= 0 for x in (M4,h)):
        raise ValueError('finite nonnegative derivative bound and width required')
    try:
        result = M4*h**4/384
    except OverflowError as exc:
        raise ValueError('bound outside floating point range') from exc
    if not math.isfinite(result):
        raise ValueError('bound outside floating point range')
    return result
