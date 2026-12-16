"""Rational bounds for arc.cpp. Proof of their use: exit.md."""
from fractions import Fraction as Q
from math import factorial

S=2**42
u=Q(1,S)
tiny=Q(S//10**8,S)
h=Q(1,8)


def check(b):
    if not b:
        raise ValueError("unsafe bound")


def trig():
    # Taylor terms at rounded argument of size <=1. Each term's two
    # operations cost <=2 ulps plus previous error divided by the index.
    e=Q(0)
    total=Q(0)
    for j in range(1,17):
        e=2*u+e/j
        total+=e
    # Complex Euclidean error. Even the degree 15 sine remainder is
    # bounded using Taylor through 16 (the 16th term is zero).
    t=u+total+Q(2,factorial(17))
    for _ in range(4):
        t=t*(2+t)+4*u
    check(t<Q(1,10**9)<tiny)
    print("complex trig error <",float(t)+1e-20)


def local():
    # Exact bounds on scaled Taylor coefficients of each angle and
    # sine/cosine, plus rounding errors on the computed coefficients.
    a=[0,6*h]
    b=[Q(1)]
    da=[0,u]
    db=[Q(1,10**9)]
    for k in range(11):
        if k:
            b.append(sum(j*a[j]*b[k-j] for j in range(1,k+1))/k)
            db.append(2*u+sum(j*(da[j]*(b[k-j]+db[k-j])+a[j]*db[k-j])
                               for j in range(1,k+1))/k)
        scale=4*h*h/((k+1)*(k+2))
        a.append(scale*b[k])
        da.append(u+scale*db[k])
    check(len(a)==13 and max(b)==1 and max(a)<1)
    check(max(db)<tiny and max(da)<tiny)
    # Degree 11 for positions, degree 10 for velocities.
    pos=sum(da[:12])+a[12]
    vel=(sum(j*da[j] for j in range(1,12))+12*a[12])/h
    # Two computed coordinates, the third imposed by sum zero.
    check(pos<Q(1,10**8) and vel<Q(6,10**7))
    check(3*pos**2+vel**2<Q(1,10**6)**2)
    print("per independent component; position and velocity bounds",float(pos),float(vel))


def series_bound(x):
    return sum(x**j/factorial(j) for j in range(10))+x**10/factorial(10)/(1-x/11)


def growth():
    check(3*h*h<Q(22,100)**2 and series_bound(Q(22,100))<Q(5,4))
    # exp(t)<=1+t+3t^2/5 on [0,.22].
    t=Q(22,100)
    check(series_bound(t)<1+t+Q(3,5)*t*t)
    check(4*Q(5,4)**2<3*Q(3,2)**2)
    check(40*h*h/12+Q(1,10**6)<Q(54,1000))
    check(2771**2<16**2*3*100**2 and 6*Q(100,2771)+u<t)
    check(3*Q(116,100)**2>4)
    check(4*h*h/8==Q(1,128))
    check(3*Q(83,100)**2>2)
    check(Q(62832,10000)<Q(1609,256))
    # Simple Machin enclosure: pi=16 atan(1/5)-4 atan(1/239).
    def atan(k,n):
        return sum(Q((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(n))
    lo=16*atan(5,8)-4*atan(239,3)
    hi=16*atan(5,9)-4*atan(239,2)
    check(lo**2>3*Q(14,8)**2 and hi*2<Q(62832,10000) and hi**2<10)
    print("growth, speed, interpolation and angular constants passed")


if __name__=="__main__":
    trig()
    local()
    growth()
