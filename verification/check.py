"""Exact counts and an independent finite-dimensional support calculation."""
from math import comb
from statistics import NormalDist

for n in [100, 400, 1600]:
    t = n//5
    m = n//2
    counts = [comb(m,a)*comb(m,t-a) for a in range(t+1)]
    den = comb(n,t)
    assert sum(counts)==den
    assert sum(c*(2*a-t)**2 for a,c in enumerate(counts))*(n-1)==t*(n-t)*den
    tail = sum(c for a,c in enumerate(counts) if 2*a-t > .4*n**.5)/den
    print(n, tail)
assert abs(tail-NormalDist().cdf(-1)) < .025
for d,e,D in [(1,1,2),(4,2,15),(2,5,10)]:
    fluctuation = d*e*(d+e)/(D*(D+1))-d*e*e/(D*D)
    assert 0 <= fluctuation <= d*d*e/(D*D)
print('PASS')
