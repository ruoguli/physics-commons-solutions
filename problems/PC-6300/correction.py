"""Square-cell 2DEG Ewald quadrature corrections, Hartree atomic units.

x=q/k_F; all returned energies are r_s times energy per particle.
A correction model is not a substitute for an independently measured v_N.
"""
from functools import lru_cache
from math import pi, sqrt
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import CubicSpline
from scipy.special import erfc

# 4 zeta(2) beta(2) = sum_{(j,k)!=0} (j*j+k*k)^(-2).
Z_SQUARE_2 = 6.02681203969194012354626019272828558

@lru_cache(maxsize=128)
def shell_table(max_norm2):
    m=int(np.floor(np.sqrt(max_norm2)))
    a=np.arange(-m,m+1,dtype=np.int64)
    z=(a[:,None]**2+a[None,:]**2).ravel()
    z=z[(z>0)&(z<=max_norm2)]
    vals,deg=np.unique(z,return_counts=True)
    return vals,deg

def madelung_constant(alpha=sqrt(pi),max_index=8):
    n=np.arange(-max_index,max_index+1)
    z=(n[:,None]**2+n[None,:]**2).ravel();r=np.sqrt(z[z>0])
    return float(np.sum((erfc(alpha*r)+erfc(pi*r/alpha))/r)
                 -2*alpha/sqrt(pi)-2*sqrt(pi)/alpha)

MADELUNG=madelung_constant()

def pole_structure(x,rs,theta):
    """Plasmon/free-particle reference with exact finite-T slope, not RPA."""
    x=np.asarray(x,dtype=float)
    w=np.sqrt(x**4+2*sqrt(2)*rs*x)
    out=np.zeros_like(x)
    np.divide(x*x,w*np.tanh(w/(2*theta)),out=out,where=x>0)
    return out

def derivative(fun,x,h=1e-4):
    return float((fun(x-2*h)-8*fun(x-h)+8*fun(x+h)-fun(x+2*h))/(12*h))

class StructureModel:
    """Plasmon reference plus clamped cubic residual; explicit x^-3 tail.

    The first point must be zero, and is reset to the exact S(0)=0.
    Tail assumptions are recorded and must be varied in physical validation.
    """
    def __init__(self,x,y,rs,theta,tail_coefficient=None):
        self.x=np.asarray(x,dtype=float).copy()
        self.y=np.asarray(y,dtype=float).copy()
        self.rs=float(rs);self.theta=float(theta)
        if self.x[0]!=0 or np.any(np.diff(self.x)<=0):
            raise ValueError('Require sorted, distinct nodes including x=0')
        self.y[0]=0
        self.Q=float(self.x[-1])
        self.c3=float((1-self.y[-1])*self.Q**3 if tail_coefficient is None else tail_coefficient)
        if tail_coefficient is not None:
            self.y[-1]=1-self.c3/self.Q**3
        base=lambda t:pole_structure(t,rs,theta)
        residue=self.y-base(self.x)
        right=3*self.c3/self.Q**4-derivative(base,self.Q)
        self.spline=CubicSpline(self.x,residue,bc_type=((1,0.0),(1,right)))
    def __call__(self,x):
        a=np.asarray(x,dtype=float);a0=np.minimum(a,self.Q)
        y=pole_structure(a0,self.rs,self.theta)+self.spline(a0)
        return np.where(a<=self.Q,y,1-self.c3/np.maximum(a,1e-100)**3)
    def continuum(self,order=32):
        # Exact tail integral; split at every spline knot, and geometrically near 0.
        tiny=self.theta**2/(2*sqrt(2)*self.rs)
        cuts=np.unique(np.r_[self.x,np.geomspace(max(tiny*1e-5,1e-12),self.x[1],32)])
        cuts=cuts[(cuts>=0)&(cuts<=self.Q)]
        z,w=leggauss(order);lo=cuts[:-1];hi=cuts[1:]
        q=(hi-lo)[:,None]/2*z+(hi+lo)[:,None]/2
        val=np.sum((hi-lo)/2*((self(q)-1)@w))
        return float((val-self.c3/(2*self.Q**2))/sqrt(2))
    def finite(self,N):
        k=sqrt(2*pi/N)
        z,d=shell_table(int(np.floor((self.Q/k)**2)))
        x=k*np.sqrt(z)
        terms=np.sum(d*(self(x)-1)/x)
        remainder=Z_SQUARE_2-np.sum(d/z.astype(float)**2)
        terms-=self.c3/k**4*remainder
        return float(terms/(sqrt(2)*N)+MADELUNG/(2*sqrt(pi*N)))
    def delta(self,N):
        return self.continuum()-self.finite(N)

def data_shells(curve,N):
    k=sqrt(2*pi/N)
    z=np.rint((curve.x/k)**2).astype(int)
    zz,d=shell_table(int(z[-1]))
    if not np.array_equal(z,zz):
        raise ValueError(f'Incomplete or repeated radial shell inventory: {curve.path}:{curve.index}')
    exact=k*np.sqrt(zz)
    if np.max(np.abs(exact-curve.x))>6e-5:
        raise ValueError('Coordinates incompatible with declared N and q/k_F')
    return exact,d

def taper(x,Q,start_fraction=0.8):
    t=np.clip((np.asarray(x)/Q-start_fraction)/(1-start_fraction),0,1)
    # C2 at both ends, for smooth sensitivity to the last retained shells.
    return 1-10*t**3+15*t**4-6*t**5

def residual_estimate(curve,N,model,Q=None,start_fraction=0.8):
    """r_s energy residual from measured modes. No unknown covariance assumed.

    Return independent-mode standard error AND a worst-correlation upper bound
    using the supplied marginal standard errors. They are NOT confidence bounds
    on model bias or the unmeasured ultraviolet residual.
    """
    x,d=data_shells(curve,N)
    window=np.ones_like(x) if Q is None else taper(x,Q,start_fraction)
    weights=d/(sqrt(2)*N*x)*window
    residual=float(weights@(curve.y-model(x)))
    se_diag=float(np.linalg.norm(weights*curve.err))
    se_max=float(np.sum(np.abs(weights)*curve.err))
    return residual,se_diag,se_max

if __name__=='__main__':
    print('square Madelung:',MADELUNG)
