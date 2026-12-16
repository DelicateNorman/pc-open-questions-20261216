"""Taylor enclosures for the equal-mass rotating flow, physical time."""
from flint import arb

# The six entries are 1, A, C, B, A^2, AC coefficients. A is a
# displacement in initial x, C in the Jacobi constant, B in initial dx/dt.
zero, one = arb(0), arb(1)
half = one/2
Z = (zero,)*6


def require(cond, why):
    if not cond:
        raise ArithmeticError(why)


def add(x, y):
    return tuple(a+b for a, b in zip(x,y))


def sub(x, y):
    return tuple(a-b for a, b in zip(x,y))


def scale(x, t):
    return tuple(a*t for a in x)


def shift(x, t):
    return (x[0]+t, *x[1:])


def mul(x, y):
    p,a,c,b,d,e = x
    q,r,s,t,u,v = y
    return (p*q, a*q+p*r, c*q+p*s, b*q+p*t,
            d*q+a*r+p*u, e*q+a*s+c*r+p*v)


def compose(x, f, f1, f2):
    _,a,c,b,d,e = x
    return (f, f1*a, f1*c, f1*b, f1*d+f2*a*a/2, f1*e+f2*a*c)


def power(x, n):
    z=x[0]
    require(z>0, "nonpositive base")
    if n==-1:
        f=1/z
    elif n==half:
        f=z.sqrt()
    elif n==-3*half:
        f=1/(z*z.sqrt())
    else:
        raise ValueError(n)
    return compose(x,f,f*n/z,f*n*(n-1)/(z*z))


def initial(x0, C):
    x=(x0,one,zero,zero,zero,zero)
    u=(zero,zero,zero,one,zero,zero)
    h=(C,zero,one,zero,zero,zero)
    left=power(scale(shift(x,half),-1),-1)
    right=power(scale(shift(x,-half),-1),-1)
    w=sub(add(add(mul(x,x),left),right),add(mul(u,u),h))
    return (x,Z,u,scale(power(w,half),-1),(one,),(zero,),(zero,),(one,))


def rhs(state):
    x,y,u,v=state[:4]
    g=add(x,scale(v,2))
    h=sub(y,scale(u,2))
    tide=zero
    for delta in (half,-half):
        d=shift(x,delta)
        r=add(mul(d,d),mul(y,y))
        w=scale(power(r,-3*half),half)
        tide-=w[0]
        g=sub(g,mul(w,d))
        h=sub(h,mul(w,y))
    if len(state)==4:
        return (u,v,g,h)
    z1,w1,z2,w2=state[4:]
    return (u,v,g,h,w1,scale(z1,tide),w2,scale(z2,tide))


def tube(state, step):
    """Picard inclusion for state and variations over a whole step."""
    box=state
    duration=zero.union(step)
    for _ in range(12):
        trial=[add(p,scale(q,duration)) for p,q in zip(state,rhs(box))]
        if all(v.contains_interior(z) for a,b in zip(box,trial)
               for v,z in zip(a,b)):
            return trial
        box=[tuple(c+arb(0,(z-c).abs_upper()*1.25+arb("1e-65"))
                   for c,z in zip(a,b)) for a,b in zip(state,trial)]
    raise ArithmeticError("failed Picard test")


def conv(x,y,n):
    z=mul(x[0],y[n])
    for j in range(1,n+1):
        z=add(z,mul(x[j],y[n-j]))
    return z


def series(state, step, order):
    """Taylor coefficients in tau, with t=t0+step*tau."""
    x,y,u,v=([z] for z in state[:4])
    z1,w1,z2,w2=([z] for z in state[4:])
    tide=[]
    d=[[shift(x[0],w)] for w in (half,-half)]
    r=[[],[]]
    g=[[],[]]
    inv=[]
    for k in range(order):
        y2=conv(y,y,k)
        du=add(x[k],scale(v[k],2))
        dv=sub(y[k],scale(u[k],2))
        for i in (0,1):
            if k>0:
                d[i].append(x[k])
            r[i].append(add(conv(d[i],d[i],k),y2))
            if k==0:
                inv.append(power(r[i][0],-1))
                g[i].append(scale(power(r[i][0],-3*half),half))
            else:
                s=Z
                for j in range(1,k+1):
                    s=add(s,scale(mul(r[i][j],g[i][k-j]),-2*k-j))
                g[i].append(scale(mul(s,inv[i]),half/k))
            du=sub(du,conv(d[i],g[i],k))
            dv=sub(dv,conv(y,g[i],k))
        h=step/(k+1)
        for a,f in zip((x,y,u,v),(u[k],v[k],du,dv)):
            a.append(scale(f,h))
        tide.append(-g[0][k][0]-g[1][k][0])
        for z,w in ((z1,w1),(z2,w2)):
            z.append((h*w[k][0],))
            w.append((h*sum(tide[j]*z[k-j][0] for j in range(k+1)),))
    return x,y,u,v,z1,w1,z2,w2


def advance(state, dt, order, box):
    base=series(state,dt,order-1)
    remainder=series(box,dt,order)
    out=[]
    for row,errors in zip(base,remainder):
        total=errors[order]
        for jet in row:
            total=add(total,jet)
        out.append(total)
    return out


def integrate(values, order):
    x0,C,T=values
    state=initial(x0,C)
    t=zero
    i=0
    radius=one
    while True:
        x,y=(float(z[0].mid()) for z in state[:2])
        # Floats only choose an exact dyadic step. Prove the step separately.
        bound=int(0.071*((x+0.5)**2+y*y)**0.75*2**28)
        step=arb(bound)/2**28
        last=bool(T-t < step*1.1)
        dt=T-t if last else step
        require(dt>0 and i<250, "bad step")
        box=tube(state,dt)
        require(box[1][0]<0 or (box[3][0]<0 and i==0), "y sign")
        require(box[0][0]<0 or box[2][0]>0, "x not transverse")
        for offset in (half,-half):
            r=((box[0][0]+offset)**2+box[1][0]**2)
            require(r>arb("0.00022"), "near collision")
            if r.lower()<radius:
                radius=r.lower()
        state=advance(state,dt,order,box)
        i+=1
        if last:
            return state,i,radius
        t+=dt


def shooting(state):
    """Fixed-time equations x=v=0 and G=u*v_A-vdot*x_A=0."""
    from flint import arb_mat
    x,y,u,v=state[:4]
    _,_,p,q=rhs(state[:4])
    # q_t from the directional derivative of the acceleration along the flow
    w=rhs([(z[0],f[0],*Z[2:]) for z,f in zip(state,(u,v,p,q))])[3][1]
    g=sub(mul(u,(v[1],2*v[4],v[5],*Z[3:])),
          mul(q,(x[1],2*x[4],x[5],*Z[3:])))
    gt=p[0]*v[1]+u[0]*q[1]-w*x[1]-q[0]*u[1]
    f=arb_mat([[x[0]],[v[0]],[g[0]]])
    j=arb_mat([[x[1],x[2],u[0]], [v[1],v[2],q[0]], [g[1],g[2],gt]])
    return f,j
