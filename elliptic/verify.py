"""Verify an upper certificate and the small integer facts using bit arithmetic."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import xor
from pathlib import Path
import sys


def ny(v):
    return (v & (v >> 5)).bit_count()


def quad(v):
    return (ny(v)^v^(v >> 5)) & 1


def pairing(u,v):
    return (((u >> 5)&v).bit_count()+((v >> 5)&u).bit_count()) & 1


P = [v for v in range(1,1024) if quad(v)==0]
lines = []
for a,b in combinations(P,2):
    c=a^b
    if b<c and not pairing(a,b):
        e=ny(a)+ny(b)-ny(c)+2*((a >> 5)&b).bit_count()
        if e%2 or quad(c):
            raise ArithmeticError("bad line")
        lines.append((a,b,c,(e//2)%2))


def check(bits,expected):
    if len(bits)!=495 or set(bits)-set("01"):
        raise ValueError("expected exactly 495 bits")
    f=dict(zip(P,map(int,bits)))
    deg=Counter()
    d=0
    for a,b,c,neg in lines:
        if f[a]^f[b]^f[c]^neg:
            deg.update((a,b,c))
            d+=1
    if d!=expected:
        raise ValueError(f"claimed {expected}, found {d}")
    w=reduce(xor,(v for v in P if f[v]),0)
    if any((deg[x]-d-pairing(x,w))%2 for x in P):
        raise ArithmeticError("parity relation")
    return deg


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    assert (len(P),len(lines))==(495,19635)
    assert set(Counter(x for a,b,c,_ in lines for x in (a,b,c)).values())=={119}
    base=check("0"*495,8020)
    assert all(base[x]%2==0 for x in P)
    print("495 points; 19635 contexts; degree 119. All-plus: 8020, local counts all even.")
    file=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("witness.txt")
    expected=int(sys.argv[2]) if len(sys.argv)>2 else 7087
    s=file.read_text().strip()
    counts=check(s,expected)
    print("verified",expected,"local violations",sorted(Counter(counts[x] for x in P).items()))
    if len(sys.argv)==1:
        for bad,budget in [(s[:-1],7087),("x"+s[1:],7087),(s,7086),
                           (str(1-int(s[0]))+s[1:],7087),("0"*495,7087)]:
            try:
                check(bad,budget)
            except ValueError:
                continue
            raise AssertionError("false certificate accepted")
        print("5 negative controls rejected")
