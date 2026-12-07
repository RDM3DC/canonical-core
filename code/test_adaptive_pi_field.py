import unittest
import numpy as np
from scipy.integrate import quad
from adaptive_pi_field import Field, fixture

class FieldTests(unittest.TestCase):
    def test_flat(self):
        f=Field([[0,0]],[0]); np.testing.assert_allclose(f.Pi([0,0]),np.pi*np.eye(2))
        self.assertEqual(f.curvature([0,0]),0)
        self.assertAlmostEqual(f.curve_length([[0,0],[3,4],[3,5]]),6)
    def test_anisotropic_flat(self):
        f=Field([[0,0]],[0],anisotropy=np.log(2))
        np.testing.assert_allclose(f.lengths([[0,0],[0,0]],[[1,0],[0,1]]),[2,.5])
        self.assertEqual(f.curvature([.1,.2]),0)
        self.assertAlmostEqual(np.linalg.det(f.Pi([0,0])/np.pi),1)
    def test_curvature_center(self):
        f=Field([[0,0]],[.2],width=.5,anisotropy=.3)
        self.assertAlmostEqual(f.curvature([0,0]),np.exp(-.4)*.2/.25*2*np.cosh(.6))
    def test_curvature_fd(self):
        f=Field([[0,0],[.5,.3]],[.2,-.3],anisotropy=.2); p=np.array([.12,.24]); h=1e-4
        u=lambda x:np.log(f.scale(x)); dd=np.array([(u(p+h*d)-2*u(p)+u(p-h*d))/h**2 for d in np.eye(2)])
        self.assertAlmostEqual(f.curvature(p),-np.exp(-2*u(p))*(dd@np.exp([-.4,.4])),places=6)
    def test_quadrature(self):
        f=Field([[.22,0]],[.7],width=.1,anisotropy=.2)
        exact=quad(lambda t:np.exp(.2)*f.scale([t,0]),0,1,epsabs=1e-12)[0]
        self.assertAlmostEqual(f.lengths([0,0],[1,0],64),exact,places=11)
    def test_curve_reversal_subdivision(self):
        f=Field([[.3,.3]],[-.5]); a=f.curve_length([[0,0],[1,1]],32)
        self.assertAlmostEqual(a,f.curve_length([[1,1],[.5,.5],[0,0]],32),places=12)
    def test_kirchhoff_and_power(self):
        for mode in (False,True):
            for x in fixture(mode):
                self.assertLess(x['residual'],1e-12); self.assertLess(x['power_error'],1e-12)
                self.assertGreater(x['min_capacity'],0); self.assertGreater(x['min_length'],0)
                self.assertGreaterEqual(x['memory'],0)
    def test_feedback(self):
        a,b=fixture(False)[-1],fixture(True)[-1]
        self.assertEqual(a['curvature'],0); self.assertGreater(b['curvature'],0)
        self.assertLess(b['upper_length'],a['upper_length']); self.assertLess(b['energy'],a['energy'])
    def test_route_reversal_counterexample(self):
        fixed=fixture(False)[-1]; memory=fixture(curvature_gain=0)[-1]; coupled=fixture()[ -1]
        self.assertGreater(memory['upper'],fixed['upper'])
        self.assertLess(coupled['upper'],.5)
        self.assertLess(coupled['energy'],memory['energy'])
    def test_no_source(self):
        x=fixture(demand=0)[-1]; self.assertEqual(x['memory'],0); self.assertEqual(x['curvature'],0)
        self.assertEqual(x['energy'],0)
    def test_refinement(self):
        a,b,c=[fixture(dt=t)[-1] for t in (.1,.05,.025)]
        self.assertLess(abs(c['upper']-b['upper']),abs(c['upper']-a['upper']))
        self.assertLess(abs(c['upper']-b['upper']),.005)
    def test_invalid(self):
        for w in ([np.nan],[3]):
            with self.assertRaises(ValueError): Field([[0,0]],w)
        with self.assertRaises(ValueError): Field([[0,0]],[0],width=0)
        with self.assertRaises(ValueError): fixture(dt=.03)

if __name__=='__main__': unittest.main()
