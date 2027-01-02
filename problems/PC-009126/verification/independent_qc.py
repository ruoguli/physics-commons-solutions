"""Independent Slater-determinant sector reconstruction for one scan point.

Unlike finite_size.py's translation-orbit basis, this constructs momentum states
as Slater determinants of one-particle plane waves and independently builds the
real-space H0 and B matrices. It compares eigenvalue spectra at two couplings.
"""
from itertools import combinations
import json
import numpy as np
from scipy.linalg import eigh


def apply(mask,L,sequence):
    sign=1
    for op,j in sequence:
        j%=L; lower=mask&((1<<j)-1); odd=lower.bit_count()&1
        if op=='-':
            if not (mask>>j)&1: return None
            if odd: sign=-sign
            mask ^= 1<<j
        else:
            if (mask>>j)&1: return None
            if odd: sign=-sign
            mask |= 1<<j
    return mask,sign


def independent(L,N,m):
    states=list(combinations(range(L),N)); index={s:i for i,s in enumerate(states)}; D=len(states)
    H=np.zeros((D,D)); B=np.zeros((D,D))
    for col,s0 in enumerate(states):
        occ=set(s0)
        B[col,col]=2*sum(j in occ and (j+1)%L in occ for j in range(L))
        mask=sum(1<<j for j in s0)
        for j in range(L):
            for seq in ([('-',j+1),('+',j)],[('-',j),('+',j+1)]):
                out=apply(mask,L,seq)
                if out:
                    dst,sgn=out; H[index[tuple(j for j in range(L) if dst>>j&1)],col]+=.5*sgn
            for seq in ([('-',j),('-',j+1),('+',j+2),('+',j+1)],
                        ([('-',j+1),('-',j+2),('+',j+1),('+',j)])):
                out=apply(mask,L,seq)
                if out:
                    dst,sgn=out; B[index[tuple(j for j in range(L) if dst>>j&1)],col]+=sgn
    assert np.max(abs(H-H.T))<1e-14 and np.max(abs(B-B.T))<1e-14
    mode_states=[s for s in states if sum(s)%L==m]
    kval=2*np.pi*np.arange(L)/L
    phi=np.exp(1j*np.outer(np.arange(L),kval))/np.sqrt(L)
    U=np.array([[np.linalg.det(phi[np.ix_(np.array(x),np.array(y))]) for y in mode_states] for x in states])
    assert np.linalg.norm(U.conj().T@U-np.eye(len(mode_states)))<1e-9
    hk=U.conj().T@H@U; bk=U.conj().T@B@U
    assert np.max(abs(hk-hk.conj().T))<1e-10 and np.max(abs(bk-bk.conj().T))<1e-10
    return hk,bk


def main():
    L,N,m=13,5,1
    hk,bk=independent(L,N,m)
    from pathlib import Path
    scan=json.load(open(Path(__file__).resolve().parent.parent/'finite_size_output.json'))
    selected=[x for x in scan if (x['L'],x['N'],x['m'])==(L,N,m)]
    for lam in (.3,1.0):
        ref=eigh(hk+lam*bk,eigvals_only=True,check_finite=False)
        row=min(selected,key=lambda x:abs(x['lambda']-lam))
        # Confirm stored scan value's nearest-neighbor-ratio directly.
        gaps=np.diff(np.sort(ref)); gaps=gaps[int(.1*len(gaps)):int(.9*len(gaps))]
        rr=np.minimum(gaps[:-1],gaps[1:])/np.maximum(gaps[:-1],gaps[1:])
        print(f'L={L} N={N} m={m} lambda={lam:g} dim={len(ref)} independent <r>={rr.mean():.12f}; '
              f'orbit construction <r>={row["rbar"]:.12f}; delta={abs(rr.mean()-row["rbar"]):.3e}')
        assert abs(rr.mean()-row['rbar'])<1e-10
    print('PASS: two independent basis constructions agree.')
if __name__=='__main__': main()
