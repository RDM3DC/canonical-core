"""Experimental 2D material metric, not a reconstructed optical screen.
All coordinates and parameters are nondimensional. No physical law claimed.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss


class Field:
    """g=exp(2u) diag(exp(2a),exp(-2a)); u is a smooth Gaussian sum."""
    def __init__(self, centers, weights, width=.4, anisotropy=0.):
        self.centers = np.array(centers, float, copy=True)
        self.weights = np.array(weights, float, copy=True)
        self.width, self.a = float(width), float(anisotropy)
        if (self.centers.ndim != 2 or self.centers.shape[1] != 2 or
                not len(self.centers) or self.weights.shape != (len(self.centers),) or
                not np.isfinite(self.centers).all() or not np.isfinite(self.weights).all() or
                np.sum(abs(self.weights)) > 2 or not .01 <= self.width <= 100 or
                not -2 <= self.a <= 2):
            raise ValueError('bounded finite field required')

    def _terms(self, x):
        x = np.asarray(x, float)
        if x.shape[-1:] != (2,) or not np.isfinite(x).all():
            raise ValueError('finite 2D points required')
        d = (x[..., None, :] - self.centers)/self.width
        return d, np.exp(-np.sum(d*d, axis=-1)/2)*self.weights

    def scale(self, x):
        return np.exp(self._terms(x)[1].sum(axis=-1))

    def Pi(self, x):
        """Declared metric representative, not a Jacobi tensor."""
        return np.pi*self.scale(x)[..., None, None]*np.diag(np.exp([self.a,-self.a]))

    def curvature(self, x):
        d, w = self._terms(x)
        h = np.sum(w[..., None]*(d*d-1), axis=-2)/self.width**2
        return -np.exp(-2*w.sum(axis=-1))*(h @ np.exp([-2*self.a,2*self.a]))

    def lengths(self, p, q, order=16):
        p,q = np.asarray(p,float),np.asarray(q,float)
        if p.shape != q.shape or p.shape[-1:] != (2,) or not 2 <= order <= 128:
            raise ValueError('matching segment endpoints and quadrature order required')
        t,w = leggauss(order)
        d = q-p
        x = p[...,None,:]+(t+1)[:,None]*d[...,None,:]/2
        return np.linalg.norm(d*np.exp([self.a,-self.a]),axis=-1)*(self.scale(x)@w)/2

    def curve_length(self, points, order=16):
        p=np.asarray(points,float)
        if p.ndim != 2 or len(p)<2:
            raise ValueError('polyline required')
        return float(self.lengths(p[:-1],p[1:],order).sum())


def fixture(feedback=True, anisotropy=.25, dt=.05, duration=5., order=16, demand=1., curvature_gain=.15):
    """Two competing paths; current -> decaying path memory -> metric -> flow.
    Frozen forcing per step, fixed total injected current, reduced ACFN variant.
    """
    if not 0 < dt <= .2 or not 0 < duration <= 20 or not 0 <= demand <= 2 or not 0 <= curvature_gain <= 1:
        raise ValueError('bounded simulation parameters required')
    steps=round(duration/dt)
    if steps<1 or not np.isclose(steps*dt,duration):
        raise ValueError('duration must be a multiple of dt')
    p=np.array([[0.,0.],[.5,.35],[.5,-.55],[1.,0.]])
    e=np.array([[0,1],[1,3],[0,2],[2,3]])
    x,y=p[e[:,0]],p[e[:,1]]
    D=np.zeros((4,4)); D[e[:,0],np.arange(4)]=1; D[e[:,1],np.arange(4)]=-1
    source=np.array([demand,0.,0.,-demand]); C=np.ones(4); M=np.zeros(4)
    centers=(x+y)/2; history=[]
    for i in range(steps+1):
        # Bounded smooth metric response; high-memory paths become shorter.
        weights=-.9*M/(1+M.sum()) if feedback else np.zeros(4)
        f=Field(centers,weights,anisotropy=anisotropy)
        L=f.lengths(x,y,order); G=C/L
        K=f.curvature(p); Lap=(D*G)@D.T
        v=np.r_[np.linalg.solve(Lap[:3,:3],source[:3]),0.]
        I=G*(D.T@v); drop=float(source@v)
        history.append(dict(t=i*dt,upper=float(I[0]),lower=float(I[2]),
            energy=drop,residual=float(np.max(abs(D@I-source))),
            power_error=abs(drop-float(np.sum(I*I/G))),
            curvature=float(np.max(abs(K))),min_capacity=float(C.min()),
            memory=float(M.sum()),min_length=float(L.min()),upper_length=float(L[:2].sum())))
        if i==steps: break
        # Exact scalar relaxation under frozen nonnegative forcing.
        M=np.exp(-dt)*M+(-np.expm1(-dt))*abs(I)
        target=.1+abs(I)+curvature_gain*abs(K[e[:,0]]-K[e[:,1]])
        C=np.exp(-dt)*C+(-np.expm1(-dt))*target
    return history
