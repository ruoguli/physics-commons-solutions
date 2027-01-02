"""Finite-size XX + bilocal spacing-ratio scan for PC-009126.

The scan uses odd particle number (periodic Jordan-Wigner fermions), fixed N,
translation eigenvalue, and generic momentum sectors k != 0, pi.  The perturbation
is exactly B=2 sum_j n_j n_{j+1}+sum_j(d^dagger_{j+1,1} d_{j,1}+h.c.),
with d_{j,1}=c_{j+1}c_j.  Units match the PC card: H0 has hopping 1/2.
"""
from itertools import combinations
import argparse, json, math, time
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import eigh


def act(mask, L, ops):
    """Apply a right-to-left list of ('ann'|'cre', site) fermion operators."""
    amp = 1
    for kind, site in ops:
        site %= L
        bit = 1 << site
        parity = (mask & (bit - 1)).bit_count() & 1
        if kind == 'ann':
            if not mask & bit:
                return None
            amp *= -1 if parity else 1
            mask ^= bit
        else:
            if mask & bit:
                return None
            amp *= -1 if parity else 1
            mask |= bit
    return mask, amp


def make_operators(L, N):
    states = [sum(1 << j for j in row) for row in combinations(range(L), N)]
    ix = {s:i for i,s in enumerate(states)}
    hr, hc, hv, br, bc, bv = [], [], [], [], [], []
    for col, s in enumerate(states):
        diag = sum(bool((s >> j)&1 and (s >> ((j+1)%L))&1) for j in range(L))
        if diag:
            br.append(col); bc.append(col); bv.append(2.0*diag)
        for j in range(L):
            # H0 = 1/2 sum (c^dag_j c_{j+1}+h.c.)
            for ops in ([('ann',(j+1)%L),('cre',j)], [('ann',j),('cre',(j+1)%L)]):
                out = act(s,L,ops)
                if out:
                    dst, a = out; hr.append(ix[dst]); hc.append(col); hv.append(.5*a)
            # d^dag_{j+1,1} d_{j,1} + h.c.
            for ops in ([('ann',j),('ann',(j+1)%L),('cre',(j+2)%L),('cre',(j+1)%L)],
                        [('ann',(j+1)%L),('ann',(j+2)%L),('cre',(j+1)%L),('cre',j)]):
                out = act(s,L,ops)
                if out:
                    dst, a = out; br.append(ix[dst]); bc.append(col); bv.append(float(a))
    D = len(states)
    H = coo_matrix((hv,(hr,hc)),shape=(D,D),dtype=float).tocsr()
    B = coo_matrix((bv,(br,bc)),shape=(D,D),dtype=float).tocsr()
    return states,H,B


def shift(mask,L):
    # cyclic right shift of occupation sites. For odd N, Fock translation has sign +1.
    return ((mask << 1) & ((1<<L)-1)) | (mask >> (L-1))


def momentum_basis(states,L,N,m):
    """Sparse columns |m> with T eigenvalue exp(+2pi i m/L)."""
    idx={s:i for i,s in enumerate(states)}; seen=set(); rr=[]; cc=[]; vv=[]; col=0
    k=2*np.pi*m/L
    for rep in states:
        if rep in seen: continue
        orb=[]; x=rep
        while x not in seen:
            seen.add(x); orb.append(x); x=shift(x,L)
        q=len(orb)
        assert x==rep
        if (m*q)%L: continue
        norm=1/math.sqrt(q)
        for t,s in enumerate(orb):
            rr.append(idx[s]); cc.append(col); vv.append(norm*np.exp(-1j*k*t))
        col+=1
    U=coo_matrix((vv,(rr,cc)),shape=(len(states),col),dtype=complex).tocsr()
    return U


def ratio_stats(e):
    e=np.sort(np.asarray(e, dtype=float))
    gaps=np.diff(e)
    # Restrict to central 80% of the spectrum; no unfolding is used.
    lo=int(.1*len(gaps)); hi=int(.9*len(gaps))
    g=gaps[lo:hi]
    r=np.minimum(g[:-1],g[1:])/np.maximum(g[:-1],g[1:])
    return float(np.mean(r)), int(len(r)), float(np.min(g))


def selected_momenta(L):
    # Three generic sectors. Reflection partners are excluded; k=0, pi are excluded.
    cand=[1, max(1,L//5), max(1,L//3)]
    out=[]
    for m in cand:
        if m>=L/2: m=L-m
        if m not in out and m not in (0,L/2): out.append(m)
    return out


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--sizes',default='13:5,15:5,18:7')
    ap.add_argument('--lambdas',default='0.003,0.01,0.03,0.1,0.3,1,3,10')
    ap.add_argument('--output',default='finite_size_output.json')
    args=ap.parse_args()
    rows=[]
    for spec in args.sizes.split(','):
        L,N=map(int,spec.split(':'))
        if N%2!=1: raise ValueError('odd N required for periodic JW fermions')
        print(f'BUILD L={L} N={N}',flush=True)
        t0=time.time(); states,H,B=make_operators(L,N)
        print(f'  D={len(states)} Hnnz={H.nnz} Bnnz={B.nnz} build={time.time()-t0:.2f}s',flush=True)
        for m in selected_momenta(L):
            U=momentum_basis(states,L,N,m)
            assert abs((U.conj().T@U - __import__('scipy').sparse.eye(U.shape[1])).data).max(initial=0)<1e-10
            hk=(U.conj().T@H@U).toarray(); vk=(U.conj().T@B@U).toarray()
            Ud=U.toarray()
            hU=H@U; bU=B@U
            # Form the residual explicitly: subtracting squared norms loses precision
            # when the exact invariant-subspace residual is near machine epsilon.
            leakH=np.linalg.norm(hU.toarray()-Ud@hk)
            leakB=np.linalg.norm(bU.toarray()-Ud@vk)
            if max(leakH,leakB)>1e-8: raise RuntimeError(f'projection leakage {leakH=} {leakB=}')
            print(f'  m={m} dim={U.shape[1]} leak=({leakH:.2e},{leakB:.2e})',flush=True)
            for lam in map(float,args.lambdas.split(',')):
                e=eigh(hk+lam*vk,eigvals_only=True,check_finite=False,driver='evr')
                r,nr,mingap=ratio_stats(e)
                row={'L':L,'N':N,'m':m,'dim':len(e),'lambda':lam,'rbar':r,'nr':nr,'mingap':mingap}
                rows.append(row)
                print(f"    lambda={lam:g} <r>={r:.8f} n={nr} min_gap={mingap:.3e}",flush=True)
        with open(args.output,'w') as f: json.dump(rows,f,indent=2)
    with open(args.output,'w') as f: json.dump(rows,f,indent=2)
    print('WROTE',args.output)

if __name__=='__main__': main()
