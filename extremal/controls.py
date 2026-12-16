"""Challenge the sufficient-inequality checker, not the physics conjecture."""
from dataclasses import replace
from fractions import Fraction as Q
from verify import verify, plan


def main():
    grid=0
    for k in (0,1,3,23):
        for m in (Q(0),Q(3,8),Q(5),Q(10**6)):
            for e in (m+1,m+Q(1,2)+Q(1,10**20),m+100):
                verify(plan(e,m,k))
                grid+=1
    p=plan(Q(3,4),Q(1,4),3)
    # An independent shorter choice still passes (mass ratio 125/64768).
    verify(replace(p,length=p.length/1000))
    grid+=1
    changes=[
        dict(e=Q(1,2),m=0),dict(e=Q(5,8),m=Q(3,8)),
        dict(e=Q(2,5),m=0),dict(m=-1),dict(m=1),
        dict(e=0.75),dict(A=True),dict(k=-1),dict(count=p.count-1),
        dict(lam=p.e),dict(lam=-p.lam),dict(lam=Q(1,8)),
        dict(A=p.A-1),dict(B=p.B-1),dict(H=p.H-1),
        dict(spacing=p.spacing-1),dict(start=2*p.start),
        dict(late=4*p.late),dict(late=-p.late),dict(rate=Q(1)),
        # The second of these fails on the mass term alone (625/32384).
        dict(length=1),dict(length=p.length/10000),dict(rate=0)]
    for bad in changes:
        try:
            verify(replace(p,**bad))
        except ValueError:
            continue
        raise AssertionError(f"accepted incorrect plan: {bad}")
    print(f"Accepted {grid} plans; rejected {len(changes)} invalid certificates.")


if __name__=="__main__":
    main()
