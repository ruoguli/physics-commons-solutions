from decimal import Decimal as D, getcontext
getcontext().prec=70
ROWS={
 ('25–16','LW+X-ray'):(D('2.64e8'),D('0.340'),D('6.24e5')),
 ('25–16','LW-only'):(D('5.47e8'),D('0.323'),D('6.30e5')),
 ('16–14','LW+X-ray'):(D('3.21e8'),D('0.523'),D('8.40e5')),
 ('16–14','LW-only'):(D('2.73e8'),D('0.588'),D('1.31e6')),
 ('14–9','LW+X-ray'):(D('2.62e9'),D('0.391'),D('9.00e5')),
 ('14–9','LW-only'):(D('2.85e8'),D('0.733'),D('1.62e6')),
}
def logf(M,p):
    m0,b,mc=p
    return b*(M.ln()-m0.ln())-(mc/M)**2
def quantile(p, probability):
    target=D(probability).ln()
    lo=D('1e3').ln(); hi=D('1e12').ln()
    for _ in range(260):
        mid=(lo+hi)/2
        if logf(mid.exp(),p)<target: lo=mid
        else: hi=mid
    return ((lo+hi)/2).exp()
def f(M,p):
    v=logf(M,p).exp()
    return min(D(1),v)
print('Eq. (3) quantile replay using Table 2 parameters transcribed from arXiv:2603.26353v2')
OUT={}
for key,p in ROWS.items():
    qs=[quantile(p,x) for x in ('0.1','0.5','0.9')]
    assert qs[0]<qs[1]<qs[2]
    assert all(abs(f(q,p)-D(x)) < D('1e-50') for q,x in zip(qs,('0.1','0.5','0.9')))
    width=(qs[2]/qs[0]).ln()/D(10).ln()
    OUT[key]=qs
    print(f'{key[0]} | {key[1]} | M10={qs[0]:.12E} | M50={qs[1]:.12E} | M90={qs[2]:.12E} | width={width:.12f}')
for z in ('25–16','16–14','14–9'):
    ratio=OUT[(z,'LW+X-ray')][1]/OUT[(z,'LW-only')][1]
    print(f'{z} | X/LW M50 ratio={ratio:.12f}')
print('PASS')
