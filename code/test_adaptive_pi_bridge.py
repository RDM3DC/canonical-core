import math
import unittest
import numpy as np
from adaptive_pi_bridge import Screen, propagate, phase_step


class BridgeTests(unittest.TestCase):
    def test_flat(self):
        S = propagate(lambda t: np.zeros((2,2)), 2., max_step=.1)
        np.testing.assert_allclose(S.A, np.eye(2), atol=1e-12)
        self.assertAlmostEqual(S.optical()['abs_mu'], 1.)

    def test_constant_tidal(self):
        S = propagate(lambda t: np.diag([1., -1.]), .8, max_step=.1)
        np.testing.assert_allclose(S.A, np.diag([math.sin(.8), math.sinh(.8)])/.8, atol=1e-11)

    def test_rotated_tidal(self):
        Q = np.array([[.6,-.8],[.8,.6]])
        S = propagate(lambda t: Q@np.diag([1.,-1.])@Q.T, .8, max_step=.1)
        np.testing.assert_allclose(S.A, Q@np.diag([math.sin(.8),math.sinh(.8)])@Q.T/.8, atol=1e-11)

    def test_varying_tidal_convergence(self):
        def R(t):
            return np.array([[.2+t, .3*math.sin(t)],[.3*math.sin(t),-.1]])
        a=propagate(R, 2, max_step=.2).A
        b=propagate(R, 2, max_step=.025, rtol=1e-13, atol=1e-14).A
        np.testing.assert_allclose(a,b,atol=1e-10)

    def test_area_blind_to_shape(self):
        S = Screen(math.pi*np.diag([2.,.5]))
        r,O,T,p = S.factors()
        self.assertAlmostEqual(r,1.)
        self.assertAlmostEqual(np.linalg.det(T),1.)
        np.testing.assert_allclose(r*r*T,S.B)
        np.testing.assert_allclose(O@O.T,np.eye(2))
        self.assertEqual(p,1)
        np.testing.assert_allclose(S.length(np.eye(2)),[2.,.5])

    def test_rotation_and_reflection(self):
        S=Screen(math.pi*np.array([[0.,.5],[2.,0.]]))
        r,O,T,p=S.factors()
        w,V=np.linalg.eigh(T)
        np.testing.assert_allclose(r*O@(V*np.sqrt(w))@V.T,S.A)
        self.assertEqual(p,-1)
        self.assertAlmostEqual(S.optical()['abs_mu'],1.)

    def test_caustic_rejected(self):
        for A in (np.diag([1.,0.]), np.diag([1.,1e-12])):
            with self.assertRaises(ValueError): Screen(math.pi*A).optical()

    def test_curve(self):
        S=Screen(math.pi*np.diag([2.,.5]))
        self.assertAlmostEqual(S.curve_length([[0,0],[1,0],[1,1]]),2.5)

    def test_arp(self):
        S=Screen(math.pi*np.diag([2.,.5]))
        self.assertAlmostEqual(S.edge_conductance([1,0],1),.5)
        self.assertAlmostEqual(S.edge_conductance([0,1],1),2.)
        with self.assertRaises(ValueError): S.edge_conductance([0,0],1)

    def test_observer_covariance(self):
        S=Screen(math.pi*np.diag([2.,.5]))
        np.testing.assert_allclose(S.covariance(np.eye(2)),np.diag([4.,.25]))
        with self.assertRaises(ValueError): S.covariance(np.diag([1.,-1.]))

    def test_phase_monodromy(self):
        theta=0.
        for a in np.linspace(0,4*math.pi,129):
            z=np.exp(1j*a); theta,root=phase_step(z,theta)
            self.assertAlmostEqual(root*root,z)
            if abs(a-2*math.pi)<1e-12: self.assertAlmostEqual(root,-1.)
        self.assertAlmostEqual(root,1.)
        self.assertAlmostEqual(theta,4*math.pi)

    def test_invalid(self):
        with self.assertRaises(ValueError): phase_step(-1,0)
        with self.assertRaises(ValueError): phase_step(0,0)
        with self.assertRaises(ValueError): propagate(lambda t:[[1,1],[0,1]],1,max_step=.1)
        with self.assertRaises(ValueError): Screen(np.eye(3))

if __name__=='__main__': unittest.main()
