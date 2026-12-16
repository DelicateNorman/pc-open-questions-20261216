"""Certified local maximum and saddle-center in the equal-mass problem."""
from flint import arb, arb_mat, ctx
from flow import integrate, require, rhs, shooting

SEED = ("-0.5150314471971521041284804276136673231872",
        "3.6340601551749855565034553006019302838210",
        "0.7497639102866850553757164842637366932042")


def contract(f, j, r):
    # Use a point preconditioner. Include any rounding in the norm tests.
    m=j.mid().inv().mid()
    require(not m.det().contains(0), "singular preconditioner")
    error=arb_mat([[int(i==k) for k in range(3)] for i in range(3)])-m*j
    move=m*f
    bounds=[]
    for i in range(3):
        lip=sum(abs(error[i,k]) for k in range(3))
        q=lip+abs(move[i,0])/r
        require(q<1, "failed contraction")
        bounds.append(float(q.upper()))
    return bounds


def check_geometry(b,fc,faa,z1,w1,z2,w2):
    require(b>0 and fc>0 and faa>0, "inconclusive fold")
    require((z1*w2-w1*z2).contains(1), "vertical determinant")
    sv=2*(1+2*w1*z2)**2-1
    require(-1<sv<1, "no strict vertical stability")
    return sv


def check_realm(a, C):
    """Sufficient equal-mass confinement certificate, not a general orbit test."""
    require(arb(11)/4 < C < 4, "outside strict inner-gate window")
    r=arb(9)/8
    half=arb(1)/2
    require(-r<a<-half, "bad outer start")
    # x_2 > r by monotonicity of Omega_x on the right exterior interval.
    require(r-half/(r-half)**2-half/(r+half)**2 < 0, "outer collinear root")
    require(r*r+1/(r-half)+1/(r+half)<C, "circle is not forbidden")


def verify():
    ctx.prec=264
    p=[arb(z) for z in SEED]
    r=arb("1e-24")
    box=[z+arb(0,r.upper()) for z in p]
    check_realm(box[0],box[1])
    require(-1<box[0]<-arb(1)/2 and arb(7)/2<box[1]<4 and box[2]>0,
            "wrong geometric domain")
    point,steps,_=integrate(p,51)
    f,_=shooting(point)
    print("Point steps:",steps,"residual:",*[z.str(5) for z in f.entries()],flush=True)
    state,steps,dist=integrate(box,43)
    _,j=shooting(state)
    print("Box steps:",steps,"squared distance lower:",dist.str(8))
    print("Contraction bounds:",contract(f,j,r))
    x,y,u,v=state[:4]
    require(u[0]>0 and y[0]<0, "bad crossing")
    q=rhs(state)[3]
    b=y[3]-v[0]*x[3]/u[0]
    fc=v[2]-q[0]*x[2]/u[0]
    faa=(j[2,0]-j[2,2]*x[1]/u[0])/u[0]
    print("b, F_C, F_AA, curvature:",*[z.str(12) for z in (b,fc,faa,-faa/fc)])
    z1,w1,z2,w2=[z[0] for z in state[4:]]
    sv=check_geometry(b,fc,faa,z1,w1,z2,w2)
    print("Vertical index:",sv.str(12))
    require(sv>arb("-0.954") and sv<arb("-0.953"), "wrong index range")
    require(-587 < -faa/fc < -586, "wrong curvature range")
    print("One local fold in the stated box.")


if __name__ == "__main__":
    verify()
