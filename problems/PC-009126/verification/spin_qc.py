"""Independent spin-space construction of the XX and correlated-hop Hamiltonians.

Uses periodic spin bitstrings and local spin swaps (not fermion operator strings).
Checks that the Jordan-Wigner fermionic Hamiltonian implements the intended
periodic spin operators in the selected odd-N sector and generic momentum.
"""
from itertools import combinations
import math
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from finite_size import make_operators, momentum_basis


def spin_matrices(L,N):
    states=[sum(1<<j for j in row) for row in combinations(range(L),N)]
    index={s:i for i,s in enumerate(states)}; d=len(states)
    hr=[]; hc=[]; hv=[]; br=[]; bc=[]; bv=[]
    for col,s in enumerate(states):
        diag=sum(bool((s>>j)&1 and (s>>((j+1)%L))&1) for j in range(L))
        if diag:
            br.append(col); bc.append(col); bv.append(2*diag)
        # H0: periodic spin exchange, (S+_j S-_(j+1)+h.c.)/2.
        for j in range(L):
            a=(s>>j)&1; b=(s>>((j+1)%L))&1
            if a != b:
                out=s ^ (1<<j) ^ (1<<((j+1)%L))
                hr.append(index[out]); hc.append(col); hv.append(.5)
            # B correlated hop: occupied middle site gates a swap of the endpoints.
            mid=(s>>((j+1)%L))&1
            a=(s>>j)&1; c=(s>>((j+2)%L))&1
            if mid and a != c:
                out=s ^ (1<<j) ^ (1<<((j+2)%L))
                br.append(index[out]); bc.append(col); bv.append(1.)
    H=coo_matrix((hv,(hr,hc)),shape=(d,d)).tocsr()
    B=coo_matrix((bv,(br,bc)),shape=(d,d)).tocsr()
    return states,H,B


def main():
    L,N,m=13,5,1
    states,H,B=spin_matrices(L,N)
    _,Hf,Bf=make_operators(L,N)
    assert np.linalg.norm((H-Hf).toarray())<1e-12
    assert np.linalg.norm((B-Bf).toarray())<1e-12
    U=momentum_basis(states,L,N,m)
    hs=(U.conj().T@H@U).toarray(); bs=(U.conj().T@B@U).toarray()
    hf=(U.conj().T@Hf@U).toarray(); bf=(U.conj().T@Bf@U).toarray()
    print('direct spin vs fermion matrices:',np.linalg.norm(hs-hf),np.linalg.norm(bs-bf))
    for lam in (.3,1.):
        es=eigh(hs+lam*bs,eigvals_only=True,check_finite=False)
        ef=eigh(hf+lam*bf,eigvals_only=True,check_finite=False)
        err=float(np.max(abs(es-ef)))
        print(f'L={L} N={N} m={m} lambda={lam:g} dim={len(es)} max eigenvalue difference={err:.3e}')
        assert err<1e-11
    print('PASS: direct periodic-spin and Jordan-Wigner fermion constructions agree.')

if __name__=='__main__': main()
