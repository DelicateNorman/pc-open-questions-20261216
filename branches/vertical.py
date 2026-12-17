import sympy as S
s,t,z=S.symbols("s t z")
I=S.I
def phase(B):
    l=lambda v:B.subs(z,v+I)
    def F(s,t):return l(s+t)*l(-s)*l(-t)+l(-s-t)*l(s)*l(t)
    return S.factor(F(s,-t)/F(s,t))
def need(s,t):return (s-t)**2*(s*s-s*t+t*t+3)/((s+t)**2*(s*s+s*t+t*t+3))
for b in [z*z+1,z*(z*z+1),(z*z+1)**2,(z*z+1)*(z*z+4)]:
    A=phase(b)
    print('B',b,'matches',S.cancel(A-need(s,t))==0)
    print('t=i',S.factor(S.cancel(A).subs(t,I)), 'expected',S.factor(-b.subs(z,I-s)/b.subs(z,I+s)))
    print('s=oo',S.limit(A,s,S.oo))
