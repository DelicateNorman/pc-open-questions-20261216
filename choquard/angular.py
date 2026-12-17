"""Independent angular normalization via Funk-Hecke quadrature and a Bessel series."""
import mpmath as m
m.mp.dps=55
tests=0
largest=0
for d,order in [(3,'.4'),(3,'1'),(3,'2'),(4,'2.35'),(7,'1.1'),(8,'6.9')]:
    alpha=m.mpf(order)
    b=(d-alpha)/2
    nu=m.mpf(d)/2-1
    area=2*m.pi**(nu+m.mpf('.5'))/m.gamma(nu+m.mpf('.5'))
    for ratio in ['.4','.93']:
        # r=1, s=t. Omit the common Riesz constant on both sides.
        t=m.mpf(ratio)
        last=m.inf
        for j in range(6):
            def integrand(theta):
                return (m.sin(theta)**(d-2)*m.gegenbauer(j,nu,m.cos(theta)) /
                        ((1-t)**2+4*t*m.sin(theta/2)**2)**b)
            direct=area*m.quad(integrand,[0,m.mpf('.2'),m.pi/2,m.pi])/m.gegenbauer(j,nu,1)
            # Integrate each positive Bessel series term against the gamma density.
            z=4*t*t/(1+t*t)**2
            series=(2*m.pi)**(nu+1)*m.gamma(b+j)*t**j/(2**nu*m.gamma(b)*m.gamma(nu+j+1)*(1+t*t)**(b+j))
            series*=m.hyp2f1((b+j)/2,(b+j+1)/2,nu+j+1,z)
            err=abs(series/direct-1)
            assert 0<direct<last and err<m.mpf('1e-40'),(d,order,ratio,j,direct,series)
            tests+=1
            largest=max(largest,err)
            last=direct
print('angular evaluations',tests,'largest relative discrepancy',m.nstr(largest,4))
