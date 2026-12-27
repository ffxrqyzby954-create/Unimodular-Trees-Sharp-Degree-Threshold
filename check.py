"""Finite checks, independent of the limiting proof. Run with Python 3."""
from fractions import Fraction as F
from math import log
from collections import Counter

def check(d,q,v):
    assert d<q<F(1,2) and q<v
    a=v/(1-v)
    lo=a*(1-2*q)/(2*q-d)
    hi=(2*q-a)/d
    assert 0<lo<=hi and 0<a<1
    t=(lo+hi)/2
    assert a*(1-2*q)-(2*q-d)*t<=0
    assert a+d*t-2*q<=0

n=0
for i in range(1,50):
    d=F(i,100)
    for j in range(i+1,50):
        q=F(j,100)
        vmax=(2*q-d)/(1+2*q-2*d)
        assert vmax-q==(1-2*q)*(q-d)/(1+2*q-2*d)
        for p in range(1,11):
            check(d,q,q+(vmax-q)*p/10)
            n+=1
# log_5(2) < .431, and the upper endpoint is decreasing in delta.
assert 2**1000<5**431
check(F(431,1000),F(23,50),F(461,1000))
print(n,'rational triples plus the conservative degree-(3,6) check')

# Count first returns to a port in the unfolded connector by ordered
# generation pairs. Same-generation edges are allowed only at the top.
nr=0
for m in range(2,8):
    for H in range(1,10):
        steps=Counter({(0,1):m})
        for r in range(2,56):
            nxt=Counter()
            for (p,g),count in steps.items():
                for z,c in ((g-1,1),(min(H,g+1),m)):
                    nxt[g,z]+=count*(c-(z==p))
            done=nxt.pop((1,0),0)
            if r<2*H+1:
                assert done==0
            else:
                assert done<=m**(r-H)
                if r==2*H+1:
                    assert done==m**(H+1)
            steps=nxt
            nr+=1
print(nr,'first-passage counts')
