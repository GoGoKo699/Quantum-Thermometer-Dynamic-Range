"""Finite enumeration and quadrature checks."""
from math import exp, log, prod
from itertools import product

def info(a,x):
    r=exp(a-x)
    return r*r*exp(-r)/(1+exp(-r))**2

def mesh(n,L):
    return [(i+.5)*(L+2*L**.5)/n-L**.5 for i in range(n)]

g=mesh(6,2)
def mean(x):
    return sum(exp(a)/(1+exp(exp(a-x))) for a in g)
def invert(y):
    l,h=0.,2.
    for _ in range(60):
        m=(l+h)/2
        if mean(m)<y: l=m
        else: h=m
    return (l+h)/2
for x in (0,1,2):
    law=[]
    for bits in product((0,1),repeat=6):
        probs=[1/(1+exp(exp(a-x))) for a in g]
        w=prod(p if b else 1-p for b,p in zip(bits,probs))
        E=sum(b*exp(a) for a,b in zip(g,bits))
        law.append((w,E))
    assert abs(sum(w for w,E in law)-1)<1e-12
    assert abs(sum(w*E for w,E in law)-mean(x))<1e-12
    print("x, risk",x,sum(w*(invert(E)-x)**2 for w,E in law))
g=mesh(1000,25)
for x in (0,12.5,25):
    area=.035*sum(info(a,x) for a in g)
    assert abs(area-log(2))<.0001
    print("x, mesh area",x,area)
