import math
import unittest
import numpy as np
from adaptive_symbols import pi_a, gram, scale_shape, flat, surface, blind_space, phase_resolved_root, Geometry


class RegistryTests(unittest.TestCase):
    def test_flat_pi(self):
        np.testing.assert_allclose(pi_a(2*np.eye(3), 2), math.pi*np.eye(3))

    def test_gram_rotation(self):
        A = np.diag([2., .5]); Q = np.array([[0., -1.], [1., 0.]])
        np.testing.assert_allclose(gram(Q@A), gram(A))

    def test_shape(self):
        for B in (np.diag([4., .25]), np.eye(3)*9, np.array([[3., 1.], [1., 2.]])):
            rho, S = scale_shape(B)
            self.assertAlmostEqual(np.linalg.det(S), 1)
            np.testing.assert_allclose(rho**2*S, B)
            self.assertAlmostEqual(rho**len(B), math.sqrt(np.linalg.det(B)))

    def test_shape_basis(self):
        B = np.array([[3., 1.], [1., 2.]])
        Q = np.array([[.6, -.8], [.8, .6]])
        r, S = scale_shape(B); t, T = scale_shape(Q.T@B@Q)
        self.assertAlmostEqual(r, t)
        np.testing.assert_allclose(T, Q.T@S@Q)

    def test_bad_shape(self):
        for B in (np.diag([1., 0.]), np.diag([1., -1.]), [[1, 2], [0, 1]]):
            with self.assertRaises(ValueError): scale_shape(B)

    def test_roots(self):
        for n in range(2, 17):
            g = flat(n)
            for r in (.001, .7, 2.5):
                self.assertAlmostEqual(g.root(g.volume(r)), r, places=12)
        for k in (-2., -.1, 0., .1, 2.):
            g = surface(k)
            for r in (.001, .7, 1.5):
                self.assertAlmostEqual(g.decode(g.encode(r)), r, places=12)

    def test_spherical_hyperbolic(self):
        for k in (-1., 1.):
            g = surface(k)
            self.assertAlmostEqual(g.root(math.pi), 2*(math.asin(.5) if k>0 else math.asinh(.5)))

    def test_algebra(self):
        g = flat(3, L=2)
        self.assertAlmostEqual(g.add(.4, .6), 1)
        self.assertAlmostEqual(g.multiply(.4, .6), .12)
        g = surface(-1)
        a,b,c = .3,.5,.8
        self.assertAlmostEqual(g.add(g.add(a,b),c), g.add(a,g.add(b,c)))
        self.assertAlmostEqual(g.multiply(a,g.add(b,c)), g.add(g.multiply(a,b),g.multiply(a,c)))

    def test_domains(self):
        g = surface(1)
        for v in (-1, 4*math.pi, math.inf):
            with self.assertRaises(ValueError): g.root(v)
        with self.assertRaises(ValueError): g.add(2,2)
        with self.assertRaises(ValueError): g.encode(math.pi)
        with self.assertRaises(ValueError): surface(1, limit=4)

    def test_transfer(self):
        g,h,k = surface(1), surface(-1), flat(2)
        r = .8
        self.assertAlmostEqual(h.transfer(g.transfer(r,h),k), g.transfer(r,k))
        self.assertAlmostEqual(h.transfer(g.transfer(r,h),g), r)
        self.assertAlmostEqual(g.volume(r), h.volume(g.transfer(r,h)))

    def test_derivative(self):
        for k in (-1.,0.,1.):
            g = surface(k)
            r = .8
            dq = math.cosh(r/2) if k<0 else math.cos(r/2) if k>0 else 1
            self.assertAlmostEqual(g.derivative(r, 2*r), 2*r/dq)
        with self.assertRaises(ValueError): flat(2).derivative(0,1)

    def test_generic_geometry(self):
        g = Geometry(2, lambda r: math.pi*r*r*(1+r), lambda r: math.pi*(2*r+3*r*r), 2)
        self.assertAlmostEqual(g.decode(g.encode(.5)), .5)

    def test_kernel(self):
        D = np.array([[1.,2.,3.],[2.,4.,6.]])
        N, rank = blind_space(D)
        self.assertEqual(rank, 1)
        self.assertEqual(N.shape, (3,2))
        np.testing.assert_allclose(D@N, 0, atol=1e-13)
        np.testing.assert_allclose(N.T@N, np.eye(2), atol=1e-13)
        self.assertEqual(blind_space(np.eye(3))[0].shape, (3,0))
        self.assertEqual(blind_space(np.zeros((2,3)))[1], 0)

    def test_phase(self):
        self.assertAlmostEqual(phase_resolved_root(4, 0), 2)
        self.assertAlmostEqual(phase_resolved_root(4, 2*math.pi), -2)
        self.assertAlmostEqual(phase_resolved_root(4, 4*math.pi), 2)
        for t in np.linspace(0, 8*math.pi, 100):
            self.assertAlmostEqual(phase_resolved_root(4,t)**2, 4*np.exp(1j*t))
        with self.assertRaises(ValueError): phase_resolved_root(0,0)


if __name__ == '__main__':
    unittest.main()
