"""Exact boundary, symmetry and rejection tests."""
import json
from itertools import permutations
from pathlib import Path
import sympy as s
from replicas import check, covariance
from verify import measure, verify, unique


def pack(sizes, W):
    return dict(sizes=sizes, W=[[str(x) for x in row] for row in W.tolist()])


def reject(obj):
    try:
        verify(obj)
    except (ValueError, ZeroDivisionError):
        return 1
    raise AssertionError("unexpected acceptance")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    sizes = [2,2,2]
    W = 6*s.eye(6)
    for i,j,c in [(0,2,1),(1,4,-2),(3,5,3)]:
        W[i,j] = W[j,i] = c
    L = s.diag(s.Matrix([[1,2],[1,1]]), s.Matrix([[1,1],[0,2]]),
               s.Matrix([[0,1],[-1,1]]))
    D = s.diag(s.Matrix([[1,-3],[-3,1]]), s.eye(2), -2*s.eye(2))
    T = L.T*W*L
    assert check(sizes,T+s.I*D) == 1
    assert measure(sizes,T) == (1, True)
    path = Path(__file__).parent / "triangle.json"
    assert json.loads(path.read_text()) == pack(sizes,T)
    count = reject(pack(sizes,T))
    for q in [s.Rational(1,10**12), s.Rational(-1,3), s.Rational(2,3)]:
        U = W.copy()
        U[0,4] = U[4,0] = q
        R = L.T*U*L
        v, split = measure(sizes, R)
        assert v < 1 and not split
        assert covariance(sizes, R+s.I*D) == (v**2, False)
        if q == -s.Rational(1,3):
            assert check(sizes, R+s.I*D) == v**2
        for p in permutations(range(3)):
            order = [2*i+j for i in p for j in (0,1)]
            V = R.extract(order,order)
            assert measure(sizes, V) == (v, False)
            count += reject(pack(sizes,V))
    print("Gaussian triangle, complex local shears, three perturbations, six reorderings each: OK")
    I = s.eye(3)
    for M in [s.diag(1,1,0),s.diag(1,-1,-1),I+s.eye(3)[:,0]*I[1,:]]:
        count += reject(pack([1,1,1],M))
    for bad in [[],{},dict(W=[],sizes=[1,1,1]),pack([0,2,1], I),
                pack([True,1,1], I),pack([1,1], I)]:
        count += reject(bad)
    for x in ["1/0", "0.3+0.2j", 0.1, True]:
        bad = pack([1,1,1],I)
        bad["W"][0][0] = x
        count += reject(bad)
    try:
        json.loads('{"W":[],"W":[]}', object_pairs_hook=unique)
    except ValueError:
        count += 1
    assert count == 33
    print(count, "non-witnesses and malformed inputs rejected")
