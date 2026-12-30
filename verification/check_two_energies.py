"""Check the two cutoffs and the fixed-weight and mixed-energy coefficients."""
from math import exp, log, log2, pi, sqrt
from statistics import NormalDist

Phi = NormalDist().cdf
K = 2 * log2(3) * sqrt(3/16)
b = sqrt(2 * log(2))
negative = .5 - Phi(b) + Phi(b / sqrt(2))


def phi(x):
    return exp(-x*x/2)/sqrt(2*pi)


def cut(t):
    c = NormalDist().inv_cdf(Phi(t)-t*phi(t))
    F = exp(c*c/4)/sqrt(2)
    overlap = negative + Phi(c/sqrt(2))-.5 + F*(Phi(t)-Phi(c))
    return c, F, overlap


lo, hi = 1., 2.
assert cut(lo)[2] < .75 < cut(hi)[2]
for _ in range(60):
    mid = (lo+hi)/2
    if cut(mid)[2] < .75:
        lo = mid
    else:
        hi = mid
t = hi
c, F, overlap = cut(t)
u = F*t*K
fixed = K*NormalDist().inv_cdf(.75+2*(.5-negative))
pilot = negative + Phi(c/sqrt(2))-.5 + phi(t)*1.4/K
assert 0 < c < b < t and 0 < F < 1
assert abs(overlap-.75) < 1e-12
assert abs(u-1.681665725) < 1e-9 and abs(fixed-1.892941903) < 1e-9
assert pilot < .75
print(f'c={c:.12f} t={t:.12f} F={F:.12f}')
print(f'mixed={u:.12f} fixed={fixed:.12f} pilot overlap <= {pilot:.12f}')
# Independently integrate the two-sector common mass.
step = 1/50000
x = (-10 + (i+.5)*step for i in range(1000000))
num = step*sum(min(phi(z/sqrt(2))/sqrt(2),
                   phi(z)*(1 if z < 0 else F if z < t else 0)) for z in x)
assert abs(num-.75) < step
print(f'midpoint overlap={num:.8f}')
