"""Finite algebra tests for the two bounds and the shell connection."""
from fractions import Fraction as F
from random import Random

rng = Random(6703)


def sign(x):
    return (x > 0)-(x < 0)


def dot(a, b):
    return sum(v*w for v,w in zip(a, b))


def velocity(x, u):
    return [(u[i-1]*x[i-1] if i else 0) -
            (u[i]*x[i+1] if i < len(u) else 0) for i in range(len(x))]


def test(x, y, u):
    n = len(u)
    a, b = velocity(x, u), velocity(y, u)
    W = [x[i]*y[i+1]-y[i]*x[i+1] for i in range(n)]
    assert dot(a, y) == dot(u, W)
    left = sum(sign(i-j)*(x[i]*a[i]*y[j]**2 + y[j]*b[j]*x[i]**2)
               for i in range(n+1) for j in range(n+1))
    right = sum(u[i]*W[i]*(x[i+1]*y[i+1]-x[i]*y[i]) for i in range(n))
    assert left == right
    norm = dot(x,x)
    p = [F(v*v, norm) for v in x]
    S = 0
    R = sum(2**j*v for j,v in enumerate(p))
    dx = [a[j]-2**j*x[j] for j in range(n+1)]
    assert dot(dx,x) == -R*norm
    area = 1
    for i in range(n):
        f = sum(p[i+1:])
        if 0 < f < 1:
            S += p[i]*p[i+1]/(f*(1-f))
        delta = 2**i
        area += delta*f
        speed = 2*F(dot(x[i+1:],dx[i+1:]),norm) + 2*R*f
        assert speed <= F(u[i]**2, 2*delta)
        assert speed + delta*f*(1-f) <= F(u[i]**2, delta)
        assert speed <= 2*abs(u[i]*x[i]*x[i+1])/F(norm)-2*delta*f*(1-f)
    D = sum(p[i]*sum(p[i+2:]) for i in range(n))
    assert S+2*D <= 2 and area == R


if __name__ == "__main__":
    count = 0
    for n in range(1, 17):
        for k in range(45):
            y = [rng.randint(-5,5) for _ in range(n+1)]
            u = [rng.randint(-10,10) for _ in range(n)]
            x = [int(i == k) for i in range(n+1)] if k <= n else [
                 rng.randint(-3, 3) for i in range(n+1)]
            if not any(x):
                x[0] = 1
            test(x, y, u)
            count += 1
    print(count, "exact ordering, cut and damping checks, including zero sides")
