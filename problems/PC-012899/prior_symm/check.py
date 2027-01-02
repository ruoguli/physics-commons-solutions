"""Build the radial transition matrix before taking its matrix logarithm."""
from math import comb,log,prod
import numpy as np
from scipy.linalg import logm

def rise(x,k):
    return prod(range(x,x+k))

for d in (2,3,4,9):
    for n in (2,3,5,8):
        T=np.array([[comb(n,k)*rise(j+d-1,k)*rise(n-j+1,n-k)/rise(n+d,n)
                     for k in range(n+1)] for j in range(n+1)])
        assert np.allclose(T.sum(axis=1),1)
        ev=[prod(range(n-k+1,n+1))/rise(n+d,k) for k in range(n+1)]
        assert np.allclose(np.sort(np.linalg.eigvals(T)),ev[::-1])
        m=np.arange(n+1)
        rate=(logm(T)@(m*(m-1)))[0]
        b=n*(n-1)*(d-1)*d/(d+2)/(d+1)
        pred=b*(log(ev[2])-2*(d+1)/d*log(ev[1]))
        assert pred<0 and abs(rate-pred)<1e-8
        print('d',d,'N',n,'initial derivative %.9f'%rate.real)
