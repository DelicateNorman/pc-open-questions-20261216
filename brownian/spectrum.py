"""Diagnostic only: collocation at one corner, not an eigenvalue certificate."""
import mpmath as mp

def estimate(k,dps):
    with mp.workdps(dps):
        phi=[mp.pi*(j+mp.mpf('0.5'))/(3*k) for j in range(k)]
        z=[-mp.cos(p)/mp.sqrt(2+mp.cos(p)**2) for p in phi]
        orders=[3*j+mp.mpf('1.5') for j in range(k)]
        W=[[mp.cos(m*p)*((1-u)/(1+u))**(m/2) for p,u in zip(phi,z)]
            for m in orders]
        def determinant(v):
            # Ferrers P_v^{-m} up to a row factor independent of v.
            return mp.det(mp.matrix([[w*mp.hyp2f1(-v,v+1,1+m,(1-u)/2)
                                   for w,u in zip(row,z)]
                                   for m,row in zip(orders,W)]))
        a,b=mp.mpf('1.7'),mp.mpf('1.95')
        assert determinant(a)*determinant(b)<0
        # Secant tolerance pertains only to the finite matrix.
        v=mp.findroot(determinant,(a,b),tol=mp.mpf('1e-24'),verify=False)
        eps=mp.mpf('1e-18')
        assert a<v<b and determinant(v-eps)*determinant(v+eps)<0
        return v/2

if __name__=='__main__':
    for k in (4,8,12,20,28):
        print('modes',k,'beta',mp.nstr(estimate(k,60),18),flush=True)
    print('modes 28 (90 digits)',mp.nstr(estimate(28,90),18))
