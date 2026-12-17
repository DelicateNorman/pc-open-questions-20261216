"""Rational checks, including boxes containing independently computed points."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
import json

from exclude import exclude, estimates, tighten
from verify import evaluate, moments, read_stack


def require(ok):
    if not ok:
        raise ArithmeticError("control failed")


def enclosure(m, rng):
    box = tighten([(x*Q(rng.randrange(11),10), x+(1-x)*Q(rng.randrange(11),10))
                   for x in m])
    require(all(l <= x <= h for (l,h), x in zip(box,m)))
    return box


def check_box(m,g,rng):
    a,s,b = moments(m,g)
    l,h,u,v = estimates(enclosure(m,rng),enclosure(g,rng))
    require(l <= a <= h and s <= u and b >= v)


def parts(n,total):
    for cuts in combinations(range(1,total),n-1):
        yield [Q(y-x,total) for x,y in zip((0,)+cuts,cuts+(total,))]


if __name__ == "__main__":
    rng = Random(501)
    samples = 0
    for n in range(1,9):
        for m in parts(n,8):
            for g in parts(n,8):
                widths = [z/2 for pair in zip(m,g) for z in pair]
                evaluate(widths, Q(1+rng.randrange(22),23))
                check_box(m,g,rng)
                samples += 1
    print("ordered positive grid stacks and enclosing boxes:", samples)
    for n in range(1,13):
        for d in (Q(1,10**8), Q(1,2), 1-Q(1,10**8)):
            m = [rng.randint(1,1000) for _ in range(n)]
            g = [rng.randint(1,1000) for _ in range(n)]
            h = [z for x,y in zip(m,g) for z in (Q(x,2*sum(m)),Q(y,2*sum(g)))]
            r = evaluate(h,d)
            require(evaluate(h[2:]+h[:2],d) == r)
            require(evaluate([h[0]]+h[:0:-1],d) == r)
            eq = evaluate([Q(1,2*n)]*(2*n),d)
            require(eq["F"] == Q(1,n*n) and eq["J"] == Q(24,5*n**4))
    print("36 contrast/count cases: rotation, reflection and equal repetitions")
    here = Path(__file__).resolve().parent
    h,d,data = read_stack(here/"four.json")
    F,J = data["F"],data["J"]
    require(F == Q(7,16) and J == Q(957,640))
    ok,count = exclude(2,F,d,Q(149,100),3000)
    require(ok)
    print("all four-layer competitors at F=7/16, d=1/2: J > 149/100 in",count,"boxes")
    require(not exclude(2,F,d,J,3000)[0])
    require(not exclude(2,F,d,J+1,3000)[0])
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/"bad.json"
        record = json.loads((here/"four.json").read_text())
        bad = [dict(F="1/2"),dict(J="149/100"),dict(delta="1"),dict(delta="0"),
               dict(widths=["1/3","1/4","1/6","1/4"]),
               dict(widths=["1/2","1/4","0","1/4"]),
               dict(widths=["1/3","2/3"]),dict(delta=0.5),dict(N=4)]
        for patch in bad:
            path.write_text(json.dumps(record | patch))
            try:
                read_stack(path)
            except ValueError:
                continue
            raise ArithmeticError("accepted a false certificate")
    print("9 corrupted records rejected; no false exclusions at or above the sharp minimum")
