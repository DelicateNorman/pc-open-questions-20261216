"""Independent unit, rate, and time-reversal checks. No assertion of stationarity.
Requires mpmath 1.3.0. Run python3 verify.py with assertions enabled.
"""
import mpmath as m
from itertools import product
m.mp.dps=65
h=m.mpf('0.5')
tol=m.mpf('1e-48')

def close(x,y):
    return abs(x-y)<tol*(1+abs(x)+abs(y))

def geometry(rho,eps):
    L=m.sqrt(4*rho*rho-1)
    tip=(1-L)/2
    d=h-rho/m.sqrt(2)
    assert 0<eps<tip-d
    width=lambda r: 1-2*m.sqrt(rho**2-(L/2+r)**2)
    cap=m.quad(width,[0,eps])
    A=2*m.quad(width,[0,tip])
    primitive=lambda u:u-u*m.sqrt(rho**2-u*u)-rho**2*m.asin(u/rho)
    assert close(cap,primitive(L/2+eps)-primitive(L/2))
    assert close(A,2*(primitive(h)-primitive(L/2)))
    scale=cap/(m.sqrt(2)*m.pi*A*(L+2*eps))
    return scale,cap/(A*(L+2*eps)),A

def collision(b,p):
    # First two marks: event count and signed energy sent to the right
    # with the ball on the left. Direct incoming positive relative speeds
    # and the integrated energy kernel from the proposal's source.
    b,p=m.mpf(b),m.mpf(p)
    cut=m.acos(m.sqrt(p/b)) if b>p else m.mpf(0)
    grid=sorted(set([m.mpf(0),cut,m.pi/2]))
    for j in (0,1):
        def rate(theta):
            v=m.sqrt(2*b)*m.cos(theta)
            w=m.sqrt(2*p)
            speed=sum(max(0,s*v-t*w) for s,t in product((-1,1),repeat=2))/4
            return speed*(b*m.cos(theta)**2-p)**j
        actual=(2/m.pi)*m.quad(rate,grid)
        # Analytic kernel integral on either side of b*cos^2(theta)=p.
        z=m.sin(cut)
        if j==0:
            expected=2*(m.sqrt(b)*z+m.sqrt(p)*(m.pi/2-cut))
        else:
            first=m.sqrt(b)*((b-p)*z-b*z**3/3)
            second=m.sqrt(p)*((b/2-p)*(m.pi/2-cut)-b*m.sin(2*cut)/4)
            expected=2*(first+second)
        assert close(actual*ratio,clock*expected)
        if j==0 and expected:
            assert not close(actual*ratio,2*clock*expected)

rho=m.mpf(5)/8
for eps in [m.mpf('0.03'),m.mpf('0.001'),m.mpf('1e-7')]:
    clock,ratio,A=geometry(rho,eps)
    print('depth',eps,'clock / leading term',m.nstr(clock*m.sqrt(2)*m.pi*A/eps**2,16))
    for test in [(0,0),(4,0),(0,1),(1,4),(4,1),(1,1),(2,1)]:
        collision(*test)
print('42 collision integrals passed including zero and threshold energies')

# Integrate in the radial variable sqrt(y) to avoid a singular gamma density.
def drift(x,alpha,T):
    return (1+m.sqrt(x))*(alpha*T-x)+m.sqrt(T)*m.gamma(alpha+h)/m.gamma(alpha)*((alpha+h)*T-x)

for a,T in [(h,m.mpf(1)),(m.mpf(1),m.mpf(2))]:
    for x in map(m.mpf,['0','0.25','1','20']):
        g=lambda u: (u*u-x)*(1+m.sqrt(x)+u)*2*u**(2*a-1)*m.exp(-u*u/T)/(T**a*m.gamma(a))
        assert close(m.quad(g,[0,1,m.inf]),drift(x,a,T))
    density=lambda u:2*u**(2*a-1)*m.exp(-u*u/T)/(T**a*m.gamma(a))
    assert close(m.quad(lambda u:density(u)*drift(u*u,a,T),[0,1,m.inf]),0)
print('both bath drifts and equilibrium means agree')

# Check the sign and endpoint term of the path identity on a finite reversible
# analogue. This part uses no continuum quadrature. Each unit-energy level
# has relative Gibbs weight w=exp(-1/T); w_L=1/2 and w_R=1/4.
from fractions import Fraction as Q

def finite_check():
    L,R=Q(1,2),Q(1,4)
    start=(Q(1,3),Q(3,4))
    def p(w,i):return w**i/(1+w)
    def reference(state):return p(R,state[0])*p(R,state[1])
    def initial(state):return p(start[0],state[0])*p(start[1],state[1])
    count=0
    for state in product([0,1],repeat=2):
        # The bulk swap preserves energy and counting measure. For each
        # path, compare the forward and reverse jump densities; escape
        # integrals cancel because the same configurations are traversed.
        for marks in product([0,1],repeat=4):
            now=list(state)
            fwd=initial(state)
            rev=Q(1)
            heat=0
            for side,y in zip((0,1,1,0),marks):
                now.reverse()
                x=now[side]
                bath=(L,R)[side]
                fwd*=(1+x+y)*p(bath,y)
                rev*=(1+x+y)*p(bath,x)
                now[side]=y
                if side==0:heat+=y-x
            rev*=reference(now)
            expected=initial(state)/reference(state)*(L/R)**heat
            assert fwd/rev==expected
            if heat:
                assert fwd/rev!=initial(state)/reference(state)*(R/L)**heat
            count+=1
    print('finite path likelihood ratios agree:',count)

finite_check()
