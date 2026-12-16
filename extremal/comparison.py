"""Non-rigorous comparison: integrate actual deficits in log time with DOP853."""
from cmath import exp
import math
from scipy.integrate import solve_ivp


def compare():
    e,m,l,X=.75,.25,21/32,1/4096
    # Integrate BACKWARDS with variables ((1-r)/X, r_z/X, (1-Q)/X,
    # remaining D gain / X). No Green function or interval recurrence.
    state=[0.,0.,0.,0.]
    for high,low in [(23,22),(22,0),(0,-45),(-45,-46)]:
        def ode(z,w):
            if low>=0:
                phase=-.5-1j*e
                amp,slope=(23-z,-1) if low==22 else (1,0)
            else:
                phase=-1j*l
                amp,slope=(z+46,1) if low==-46 else (1,0)
            f=exp(phase*z)*amp
            fz=exp(phase*z)*(slope+amp*phase)
            R,P,Z,_=w
            r,Q=1-X*R,1-X*Z
            g=(Z-R)*(r+Q)/(r*r)-m*m*r*r*abs(f)**2
            return -P, P-r*abs(fz)**2, -e*r*r*(f*fz.conjugate()).imag, -math.exp(z)*g
        sol=solve_ivp(ode,(high,low),state,rtol=2e-13,atol=1e-24,
                      method="DOP853",max_step=.05)
        if not sol.success:
            raise ArithmeticError(sol.message)
        state=sol.y[:,-1]
    R,P,Z,gain=state
    gap=Z-R-P
    print("DOP853: gap/X, gain/X",gap,gain)
    if not (gap>1.18 and gain>4):
        raise ArithmeticError("diagnostics disagree with enclosure")


if __name__=="__main__":
    compare()
