"""Use known spectra to stress-test both exclusion paths, including repeated roots."""
from math import comb
from flint import fmpq_poly
import sieve
import sturm
import matrices


def survives(d,e):
    assert tuple(e[:4])==sieve.prefix(d)
    for j in range(4,17):
        step,res=sieve.grid(e[:j])
        assert step and e[j]%step==res
        p=[comb(16-i,j-i)*v for i,v in enumerate(e[:j])]+[0]
        l,h=sieve.limits(p)
        assert l<=e[j]<=h
        p[-1]=e[j]
        assert sieve.real(p)
        F=fmpq_poly(p[::-1])
        assert sturm.hyperbolic(F)
    u=sturm.powers(e)
    assert any(e[8:]) or (u[4]%128==0 and u[5]%128==0 and u[6]%256==0)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for bits in (matrices.bits,[0]*495,[1]*495):
        d,rank,p,e=matrices.powercheck(bits,full=True)
        survives(d,e)
        print("actual full path retained:",d,rank)
    candidate=[1,-40,-240,-416,-224]+[0]*12
    survives(6528,candidate)
    print("retained 6528 spectral control:",candidate)
    for i in (1,2,7,14):
        a=fmpq_poly([0]*i+[1]) * fmpq_poly([1,0,1])
        assert not sturm.hyperbolic(a)
        assert not sieve.real([int(z) for z in a.coeffs()[::-1]])
    print("4 false real-root claims rejected by both tests")
