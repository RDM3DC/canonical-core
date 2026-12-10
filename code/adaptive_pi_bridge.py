"""Opt-in matrix Adaptive Pi adapters, in orthonormal transverse frames.

Research only. An optical screen is not automatically a material metric.
"""
import math
import numpy as np
from scipy.integrate import solve_ivp


class Screen:
    """Normalized Jacobi map A=Pi_a/pi, with a relative singularity guard."""
    def __init__(self, Pi, rtol=1e-10):
        A = np.asarray(Pi, dtype=float) / math.pi
        if A.shape != (2, 2) or not np.isfinite(A).all() or not 0 < rtol < 1:
            raise ValueError('finite 2x2 Pi and relative tolerance required')
        self._A = A.copy()
        self._rtol = rtol

    @property
    def A(self):
        return self._A.copy()

    @property
    def B(self):
        return self._A.T @ self._A

    def factors(self):
        U, s, Vt = np.linalg.svd(self._A)
        if s[0] == 0 or s[-1] <= self._rtol * s[0]:
            raise ValueError('singular or ill-conditioned screen')
        rho = math.exp(float(np.mean(np.log(s))))
        O = U @ Vt
        shape = (Vt.T * (s / rho)**2) @ Vt
        return rho, O, shape, int(np.linalg.slogdet(O)[0])

    def optical(self):
        rho, _, _, parity = self.factors()
        return {'pi_area': math.pi*rho, 'abs_mu': rho**-2, 'parity': parity}

    def push(self, v):
        v = np.asarray(v, dtype=float)
        if v.shape[-1:] != (2,) or not np.isfinite(v).all():
            raise ValueError('finite transverse vectors required')
        return v @ self._A.T

    def length(self, v):
        return np.linalg.norm(self.push(v), axis=-1)

    def covariance(self, C):
        C = np.asarray(C, dtype=float)
        if C.shape != (2, 2) or not np.isfinite(C).all() or not np.allclose(C, C.T, rtol=1e-12, atol=1e-14) or np.linalg.eigvalsh(C)[0] < 0:
            raise ValueError('symmetric positive semidefinite covariance required')
        return self._A @ C @ self._A.T

    def curve_length(self, points):
        """Piecewise-linear length for a single constant screen map."""
        p = np.asarray(points, dtype=float)
        if p.ndim != 2 or p.shape[1] != 2 or len(p) < 2:
            raise ValueError('at least two transverse points required')
        return float(np.sum(self.length(np.diff(p, axis=0))))

    def edge_conductance(self, v, capacity):
        """Optional graph model: capacity per mapped edge length, not a physical law."""
        capacity = float(capacity)
        length = float(self.length(v))
        self.factors()
        if not math.isfinite(capacity) or capacity < 0 or length <= 0:
            raise ValueError('nonnegative capacity and positive edge length required')
        return capacity / length


def propagate(tidal, distance, *, max_step, rtol=1e-10, atol=1e-12):
    """Solve J''=-R J, J(0)=0, J'(0)=I; return screen at distance.

    Endpoint parity is not a count of caustic crossings. No crossing certification.
    Caller supplies R in consistent parallel frames and inverse-distance squared.
    """
    distance, max_step = float(distance), float(max_step)
    if not all(math.isfinite(x) and x > 0 for x in (distance, max_step, rtol, atol)):
        raise ValueError('positive finite integration parameters required')
    def rhs(s, y):
        R = np.asarray(tidal(s), dtype=float)
        if R.shape != (2, 2) or not np.isfinite(R).all() or not np.allclose(R, R.T, rtol=1e-12, atol=1e-14):
            raise ValueError('finite symmetric optical tidal matrix required')
        return np.r_[y[4:], (-R @ y[:4].reshape(2, 2)).ravel()]
    y0 = np.r_[np.zeros(4), np.eye(2).ravel()]
    sol = solve_ivp(rhs, (0, distance), y0, method='DOP853', max_step=max_step, rtol=rtol, atol=atol)
    if not sol.success:
        raise RuntimeError(sol.message)
    return Screen(math.pi * sol.y[:4, -1].reshape(2, 2) / distance)


def phase_step(z, previous):
    """Ordinary complex phase lift; requires resolved increments < pi."""
    z, previous = complex(z), float(previous)
    if z == 0 or not all(math.isfinite(x) for x in (z.real, z.imag, previous)):
        raise ValueError('finite nonzero complex sample and previous phase required')
    a = math.atan2(z.imag, z.real)
    delta = math.remainder(a-previous, 2*math.pi)
    if math.isclose(abs(delta), math.pi, rel_tol=0, abs_tol=1e-12):
        raise ValueError('ambiguous half-turn; refine sampling')
    theta = previous + delta
    return theta, math.sqrt(abs(z))*complex(math.cos(theta/2), math.sin(theta/2))
