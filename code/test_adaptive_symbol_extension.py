import math
import unittest
import numpy as np
from adaptive_symbol_extension import orientation, deformation_rates, memory_cost, memory_uncertainty

class ExtensionTests(unittest.TestCase):
    def test_flat(self):
        rho,O,S,p=orientation(math.pi*np.eye(3))
        self.assertEqual((rho,p),(1.,1)); np.testing.assert_allclose(O,np.eye(3)); np.testing.assert_allclose(S,np.eye(3))
    def test_polar_reconstruction(self):
        for A in (np.array([[0.,-2.],[.5,0.]]),np.array([[0.,2.],[.5,0.]]),np.array([[1.,.3],[0.,1.]])):
            rho,O,S,p=orientation(math.pi*A); w,V=np.linalg.eigh(S)
            np.testing.assert_allclose(rho*O@(V*np.sqrt(w))@V.T,A,atol=1e-12)
            np.testing.assert_allclose(O.T@O,np.eye(2),atol=1e-12)
            self.assertAlmostEqual(np.linalg.det(S),1); self.assertEqual(p,np.sign(np.linalg.det(A)))
    def test_frame_change(self):
        A=np.diag([2.,.5]); Q=np.array([[.6,-.8],[.8,.6]])
        r,O,S,p=orientation(math.pi*A); t,P,T,q=orientation(math.pi*Q@A)
        self.assertAlmostEqual(r,t); np.testing.assert_allclose(P,Q@O); np.testing.assert_allclose(T,S,atol=1e-12); self.assertEqual(p,q)
    def test_singular(self):
        for A in (np.diag([1.,0.]),np.diag([1.,1e-12]),np.array([[np.nan]])):
            with self.assertRaises(ValueError): orientation(A)
    def test_expansion(self):
        H,S,W=deformation_rates(2*np.eye(3),6*np.eye(3)); self.assertAlmostEqual(H,3)
        np.testing.assert_allclose(S,0); np.testing.assert_allclose(W,0)
    def test_shear_spin(self):
        L=np.array([[2.,-3.],[1.,-2.]]); A=np.diag([2.,.5]); H,S,W=deformation_rates(A,L@A)
        self.assertAlmostEqual(H,0); np.testing.assert_allclose(S,[[2,-1],[-1,-2]]); np.testing.assert_allclose(W,[[0,-2],[2,0]])
        np.testing.assert_allclose(H*np.eye(2)+S+W,L)
    def test_expansion_fd(self):
        A=np.array([[1.,.2],[.1,2.]]); D=np.array([[.1,.4],[-.3,.2]])
        H,_,_=deformation_rates(A,D); h=1e-5
        r1=orientation(A+h*D)[0]; r0=orientation(A-h*D)[0]
        self.assertAlmostEqual(H,(math.log(r1)-math.log(r0))/(2*h),places=9)
    def test_byte_cost_split(self):
        costs={(0,4):100,(0,2):20,(2,4):25}; plan=memory_cost(4,0,lambda i,j,e:costs.get((i,j)),3)
        self.assertEqual(plan.bytes,48); self.assertEqual(len(plan.children),2)
    def test_byte_cost_overhead(self):
        plan=memory_cost(2,0,lambda i,j,e:7 if j-i==2 else 3,2); self.assertEqual(plan.bytes,7); self.assertEqual(plan.children,())
    def test_byte_cost_infeasible(self):
        with self.assertRaises(ValueError): memory_cost(4,0,lambda i,j,e:None)
        with self.assertRaises(ValueError): memory_cost(1,0,lambda i,j,e:-1)
    def test_hermite_sharp_bound(self):
        # f(t)=t^4, cubic Hermite interpolant on [0,1] = 2t^3-t^2.
        t=np.linspace(0,1,101); err=np.max(abs(t**4-(2*t**3-t**2)))
        self.assertAlmostEqual(err,memory_uncertainty(24,1))
        self.assertAlmostEqual(memory_uncertainty(24,.5),err/16)
    def test_invalid_uncertainty(self):
        for M,h in ((-1,1),(1,-1),(float('inf'),1)):
            with self.assertRaises(ValueError): memory_uncertainty(M,h)

if __name__=='__main__': unittest.main()
