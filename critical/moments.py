"""High-precision diagnostics for the tilt, not a proof of uniformity."""
from mpmath import mp

mp.dps=85

def values(a):
    # Z is normal conditioned on Z>=a. I_j = integral (z-a)^j exp(-z^2/2) dz.
    I=[mp.sqrt(mp.pi/2)*mp.erfc(a/mp.sqrt(2))]
    I.append(mp.exp(-a*a/2)-a*I[0])
    for k in range(1,6):
        I.append(k*I[k-1]-a*I[k])
    w=I[1]/I[0]
    m=[x/I[0]/w**j for j,x in enumerate(I)]
    eta,beta=a*w,w*w/2
    e=m[2]
    u=e-1
    v=m[3]-e
    h=m[4]-e*e
    det=u*h-v*v
    S=mp.log(I[0]/w)+a*a/2+eta+beta*e
    # Raw variable moment derivative via score ( -v*(Y-1)+u*(Y^2-e) )/det.
    def der(j):
        return (-v*(m[j+1]-m[j])+u*(m[j+2]-e*m[j]))/det
    logdet_der=(h+u*(der(4)-2*e)-2*v*(der(3)-1))/det
    return e,eta,beta,S,det,logdet_der

def run():
    for t in [-10000,-12,-4,0,2,10,40]:
        a=mp.mpf(t)
        e,eta,beta,S,det,score=values(a)
        assert 1<e<2 and det>0
        assert abs(eta+2*e*beta-1)<mp.mpf('1e-60')
        def derivative(i):
            return mp.diff(lambda z: values(z)[i],a)
        slope=derivative(0)
        errors=[derivative(3)/slope-beta,slope/derivative(2)+det/(e-1),
                derivative(4)/(det*slope)-score]
        assert max(map(abs,errors))<mp.mpf('1e-45')
        print(t,'u, beta*u, det Gamma, scaled derivative:',
              *[mp.nstr(z,10) for z in (e-1,beta*(e-1),det/(e-1)**3,(e-1)*score)])

if __name__=='__main__':
    run()
