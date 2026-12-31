"""Check the adaptive score and transcript peak bounds on two three-spin batches."""
from itertools import product
from math import exp,log,prod
n=3
words=list(product((0,1),repeat=n))
def prob(y,z):
    return prod(1/(1+exp((2*b-1)*exp(a-z))) for b,a in y)
def read(x):
    joint=[]
    fi=0
    def spin(a):
        u=exp(a-x)
        return u*u*exp(-u)/(1+exp(-u))**2
    gaps=(0.,.5,1.)
    fi+=sum(map(spin,gaps))
    for w in words:
        first=tuple(zip(w,gaps))
        p=prob(first,x)
        center=sum(w)
        bank=(center-.5,center+.1,center+1.)
        fi+=p*sum(map(spin,bank))
        for v in words:
            joint.append(p*prob(zip(v,bank),x))
    assert abs(sum(joint)-1)<1e-12
    return joint,fi
x=1.2
h=1e-5
p,fi=read(x)
a,_=read(x+h)
b,_=read(x-h)
direct=sum(((u-v)/(2*h))**2/q for u,v,q in zip(a,b,p))
assert abs(fi-direct)<1e-8
peaks=sum(map(max,zip(*(read(i/50)[0] for i in range(401)))))
assert peaks<(1+n*log(2))**2
print('Fisher information',round(direct,9),'grid peak sum',round(peaks,9))
