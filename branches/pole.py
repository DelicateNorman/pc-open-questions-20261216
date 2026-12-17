"""Independent comparison of vertical pole phases. Real-scaled W=(1-u^2)v+u (poles +/-1)."""
import sympy as S
s,t,z=S.symbols("s t z")
def phase(B):
    l=lambda v:B.subs(z,v+1)
    def F(s,t):return l(s+t)*l(-s)*l(-t)+l(-s-t)*l(s)*l(t)
    return S.factor(F(s,-t)/F(s,t))
def need(s,t):return (s-t)**2*(s*s-s*t+t*t-3)/((s+t)**2*(s*s+s*t+t*t-3))
def expected(B):return S.factor(-B.subs(z,1-s)/B.subs(z,1+s))
for b in [z*z-1,z*(z*z-1),(z*z-1)**2,(z*z-1)*(z*z-4),z*(z*z-1)*(z*z-4),z**3*(z*z-1)]:
    A=phase(b)
    left=S.factor(S.cancel(A).subs(t,1))
    print('B',b,'matches',S.cancel(A-need(s,t))==0)
    print('t=1',left, 'vs',expected(b),'pass',S.cancel(left-expected(b))==0)
    print('s=oo',S.limit(A,s,S.oo))
    if b==z*(z*z-1):assert S.cancel(left-expected(b))==S.cancel(A-need(s,t))==0
