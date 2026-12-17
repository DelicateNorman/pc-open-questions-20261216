"""Symbolic checks of the manufactured example in example.md."""
import sympy as s

x,y,z,R = s.symbols("x y z R",real=True)
L,m,f,h = s.symbols("lambda mu f h",positive=True)
xyz = x,y,z
p = (1-4*R)**3
stick = f*p*(1-(1-8*R)**3)
slide = f*p
height = -z*(1-z/h)**3


def surface(lam,mu,normal,tangent,vertical):
    """Return traction in Cartesian coordinates and independent volume residual."""
    u = vertical*s.Matrix([tangent/mu,0,normal/(lam+2*mu)]).subs(R,x*x+y*y)
    J = u.jacobian(xyz)
    stress = lam*s.eye(3)*J.trace()+mu*(J+J.T)
    traction = (-stress[:,2]).subs(z,0)
    load = -sum((stress[:,i].diff(v) for i,v in enumerate(xyz)),s.zeros(3,1))
    navier = mu*sum((u.diff(v,2) for v in xyz),s.zeros(3,1))
    navier += (lam+mu)*s.Matrix([J.trace().diff(v) for v in xyz])
    return traction, (load+navier).applyfunc(s.expand)


def matched(lam,mu,F,vertical):
    normal = p.subs(R,x*x+y*y)
    for tang in (stick,slide):
        q = tang.subs(f,F)
        tr,res = surface(lam,mu,p,q,vertical)
        target = s.Matrix([q.subs(R,x*x+y*y),0,normal])
        if not (tr-target).applyfunc(s.simplify).is_zero_matrix or not res.is_zero_matrix:
            return False
    return True


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for d in range(3):
        assert height.diff(z,d).subs(z,h)==0
        assert (stick-slide).diff(R,d).subs(R,s.Rational(1,8))==0
        assert p.diff(R,d).subs(R,s.Rational(1,4))==0
    assert height.subs(z,0)==0
    assert s.simplify((f*p-stick)-f*p*(1-8*R)**3)==0
    assert matched(L,m,f,height)
    assert matched(1,1,7,height)
    assert matched(-1,2,7,height)
    assert not matched(1,1,7,-height)
    assert not matched(1,1,7,2*height)
    print("Volume and boundary equations: symbolic and two concrete cases passed.")
    print("C2 interfaces checked. Reversed sign and doubled profile rejected.")
