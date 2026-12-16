"""First-contact ensemble checks only. python-flint 0.9.0 and mpmath 1.3.0."""
from flint import arb as A, ctx
import mpmath as mp

ctx.prec = 128
alpha, T, r0 = map(A, ('0.15', '0.0675', '1.03'))
eps, u0 = A('0.03'), A('0.3')
lo, hi = A('0.067'), A('0.068')

def R(t):
    return 1 + eps * (20*t).cos()

def F(t, c):
    return r0**2 + 900*t**2 - 60*r0*t*c - R(t)**2

def hit(a):
    # F(0) = 0, F'(0) negative, F'' positive. Enclose only the second zero.
    c, l, h = a.cos(), lo, hi
    assert F(l, c) < 0 < F(h, c)
    for _ in range(55):
        m = (l+h)/2
        value = F(m, c)
        if value > 0:
            h = m
        elif value < 0:
            l = m
        else:
            # The cutoff hits exactly at the first midpoint T.
            assert F(m-A('1e-21'), c) < 0 < F(m+A('1e-21'), c)
            return (m-A('1e-21')).union(m+A('1e-21'))
    return l.union(h)

def pair_gain(t, a):
    # Interval inputs enclose first contact on a whole angular cell.
    w = -20*eps*(20*t).sin()
    u = -u0*(20*t).sin()
    n = (900*t - 30*r0*a.cos())/R(t)
    # Normal departure after reflection, and a crude lab speed bound.
    assert n > 28 and n < 32 and w < 0
    # |vt^-| <= 30 r0 sin(alpha)/min R < 5, so |vt^+| < 9.
    # |vn^+| < 34; thus outgoing speed < 36.
    assert 30*r0*alpha.sin()/(1-eps) < 5
    assert 5 + 2*(5+u0)/3 < 9 and 34**2 + 9**2 < 36**2
    # New F'(0) = -2R(n-w); F'' <= 2(speed^2 + max R max |R''|).
    assert -2*(1-eps)*28 + 2*(36**2+r0*12)*(hi-lo) < 0
    # Slip work odd in the angle cancels between +/- a.
    return 2*w*(w-n) + 2*u*u/3

def integral(l, h, count=512):
    width = (h-l)/count
    a, t, z = l, hit(l), A(0)
    for j in range(1, count+1):
        b = l+j*width
        s = hit(b)
        assert s < t
        z += pair_gain(s.union(t), a.union(b))
        a, t = b, s
    return z*width/alpha

def enclosures():
    assert 900 - (20*eps)**2 - r0*12 > 0 and alpha.cos() > 0
    assert F(lo, alpha.cos()) < 0 < F(hi, A(1))
    cut = ((r0**2+900*T**2-R(T)**2)/(60*r0*T)).acos()
    assert 0 < cut < alpha
    early = integral(cut, alpha)
    late = integral(A(0), cut)
    fixed, first = 450+early, 450+early+late
    print('angle cutoff', cut)
    print('fraction hit at T', 1-cut/alpha)
    print('fixed time', fixed.lower(), fixed.upper())
    print('one impact', first.lower(), first.upper())
    assert 450 < fixed < first
    return cut, fixed, first

def cartesian():
    # Independent numerical comparison, not interval arithmetic.
    mp.mp.dps = 65
    a, stop, r = mp.mpf(3)/20, mp.mpf(27)/400, mp.mpf(103)/100

    def distance(t, theta):
        x, y = r-30*mp.cos(theta)*t, 30*mp.sin(theta)*t
        return mp.hypot(x, y) - 1 - 3*mp.cos(20*t)/100

    boundary = mp.findroot(lambda b: distance(stop, b), (a/2, a))

    def energy(theta):
        t = mp.findroot(lambda t: distance(t, theta), (stop, stop*11/10))
        assert mp.mpf(67)/1000 < t < mp.mpf(68)/1000
        vx, vy = -30*mp.cos(theta), 30*mp.sin(theta)
        x, y = r+t*vx, t*vy
        nx, ny = x/mp.hypot(x, y), y/mp.hypot(x, y)
        # Impulse J, with rim speed increment 2 J_t for a solid disk.
        w = -3*mp.sin(20*t)/5
        jn = 2*(w-vx*nx-vy*ny)
        jt = 2*(w/2+vx*ny-vy*nx)/3
        px, py = vx+jn*nx-jt*ny, vy+jn*ny+jt*nx
        return (px**2+py**2)/2 + jt**2

    def avg(l, h):
        return mp.quadgl(energy, [l, h], maxdegree=5)/(2*a)
    ends = avg(-a, -boundary)+avg(boundary, a)
    return boundary, ends+450*boundary/a, avg(-a, a)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    boxes = enclosures()
    numbers = cartesian()
    print('Cartesian comparison', *(mp.nstr(x, 22) for x in numbers))
    for box, num in zip(boxes, numbers):
        assert box.contains(A(mp.nstr(num, 50)))
    _, fixed, first = boxes
    assert A('460.5609') < fixed < A('460.5614')
    assert A('485.7499') < first < A('485.7513')
    assert A('0.29719539') < 1-boxes[0]/alpha < A('0.29719540')
    assert not fixed.overlaps(first) and not fixed.contains(450)
    assert not first.contains(450)
    print('Rejected: swapped means, no kick, and unchanged initial energy at T.')
