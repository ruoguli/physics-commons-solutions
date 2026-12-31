from math import gcd
for q in [5,7,11,13,17,19]:
    assert gcd(q,6)==1
    D={(2*j)%q for j in range(q)}
    T={(3*j)%q for j in range(q)}
    assert D==set(range(q)) and T==set(range(q))
print('All tested q grids are permuted by ×2 and ×3.')
