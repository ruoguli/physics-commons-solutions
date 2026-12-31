"""Standard-library reproducibility checks for extension_lambda.md."""
import math

def h(y, lam):
    return 1.0/math.cosh(y/2)**2 - (1.0/lam)/math.cosh(y/(2*lam))**2

def root(lam):
    assert lam > 1
    lo, hi = 0.0, 100.0
    assert h(lo, lam) > 0 and h(hi, lam) < 0
    for _ in range(200):
        mid=(lo+hi)/2
        if h(mid,lam)>0: lo=mid
        else: hi=mid
    return (lo+hi)/2

def simpson(f,a,b,n=200000):
    if n%2: n+=1
    dx=(b-a)/n
    s=f(a)+f(b)
    s+=4*sum(f(a+i*dx) for i in range(1,n,2))
    s+=2*sum(f(a+i*dx) for i in range(2,n,2))
    return s*dx/3

expected=[(1.5,1.872180781,0.717888525),(2.,2.122550124,1.201132424),(3.,2.494328837,1.816666770)]
for lam, ey, eI in expected:
    y=root(lam)
    I=4*(math.tanh(y/2)-math.tanh(y/(2*lam)))
    assert abs(h(y,lam))<1e-13
    assert abs(y-ey)<1e-8 and abs(I-eI)<1e-8
    assert h(0,lam) == 1-1/lam
    assert h(y+1e-7,lam)<0 and h(y-1e-7,lam)>0
    assert abs(simpson(lambda z:h(z,lam),-y,y)-I)<2e-9
    peak=1-1/lam
    for i in range(-10000,10001):
        z=i/1000
        assert h(z,lam)<=peak+1e-14
    print(f'lambda={lam:g} y={y:.9f} peak={peak:.9f} I={I:.9f} eta_coeff={(2*math.pi**2/3)*(lam**2-1):.9f}')

# Discrete positive-measure sanity checks of the localization inequality.
for lam in (1.5,2.,3.):
    y=root(lam); peak=1-1/lam
    atoms=[(-2.7,0.3),(-y,0.8),(-0.3,0.5),(0.4,1.1),(y,0.7),(2.9,0.2)]
    D=sum(m*h(x,lam) for x,m in atoms)
    mass=sum(m for x,m in atoms if abs(x)<=y)
    assert mass+1e-12 >= max(D,0)/peak
print('PASS: unique positive-lobe roots, analytic lobe area, kernel peak bound, and discrete measure localization')

# Dimensionless Gaussian examples in extension.md.
def gaussian_contrast(lam, sigma):
    norm=math.sqrt(2*math.pi)*sigma
    return simpson(lambda z:h(z,lam)*math.exp(-z*z/(2*sigma*sigma))/norm, -16*sigma, 16*sigma, 200000)

examples=[(0.5, (0.295074391,0.451756281,0.613127638), (2.488957030,2.712532818,3.039937395)),
          (2.0, (0.108955181,0.192463581,0.303054452), (7.016780299,6.545119383,6.318250336))]
lambdas=(1.5,2.0,3.0)
for sigma, expected_D, expected_W in examples:
    for lam, ed, ew in zip(lambdas,expected_D,expected_W):
        D=gaussian_contrast(lam,sigma)
        eta=0.005+(2*math.pi**2/3)*(lam**2-1)*0.0002
        W= (4*(math.tanh(root(lam)/2)-math.tanh(root(lam)/(2*lam))))/(D-eta)
        assert abs(D-ed)<2e-8 and abs(W-ew)<3e-7
    print(f'Gaussian sigma/t={sigma:g}: D/A={[round(gaussian_contrast(l,sigma),9) for l in lambdas]}')
    print(f'  W/t upper={[round((4*(math.tanh(root(l)/2)-math.tanh(root(l)/(2*l))))/(gaussian_contrast(l,sigma)-0.005-(2*math.pi**2/3)*(l**2-1)*0.0002),9) for l in lambdas]} true={math.sqrt(2*math.pi)*sigma:.9f}')
print('PASS: dimensionless Gaussian comparison and width bounds')
