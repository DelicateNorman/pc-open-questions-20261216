"""Sensitivity check: retain the printed decimals and insert a missing plus."""
from energy import X,pulse,A,pi,lattice,mean,check,factorial

def variant():
    p,_=pulse(['1','-0.0015','-0.000003','-2e-10','-2e-13'])
    p+=A('-3e-6')*256*(A('11.67')-A('6.5625'))
    p+=A('-2e-10')*4096*(A('.0625')*X*X-A('.001875'))
    p+=A('-2e-13')*65536*A('-.06640625')
    h=p+2*X*p.derivative()-p.derivative().derivative()
    t=72*pi
    tail=2*48*10*36*12*(-t/2+324/t).exp()*t**18/factorial(18)
    check(tail<A('1e-16'),'larger degree tail')
    moments=[]
    for axis,v in enumerate((X*X*p,h-X*X*p)):
        r,e=lattice(p,v)
        check(sum(map(abs,r.values()))-1<A('.1'),'Gram')
        check(sum(map(abs,e.values()))<2,'moment')
        check(sum(index[axis]*abs(u) for index,u in r.items())<A('.1'),'derivative')
        moments.append(mean(r,e,160,axis)+A(0,'3e-15'))
    J=2*(moments[0]*moments[1]).sqrt()
    S=J/(4*pi)
    print('variant',J.str(16),S.str(16))
    check(A('.08119872859266')<S<A('.08119872859268'),'variant result')
if __name__=='__main__':variant()
