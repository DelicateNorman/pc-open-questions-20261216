"""Invalid certificates, exceptional symmetry and nonsymmetric probes."""
import json
from pathlib import Path

import numpy as np

from verify import certify, unique, eliminate, rows
from forward import forward, determinant


def main():
    cases = json.loads(Path(__file__).with_name("witnesses.json").read_text())
    ex = cases[0]
    bad = [None, [], {}, dict(ex, extra=0), dict(n=2, p=1009, g=ex['g'])]
    for k, values in [
            ("n", [1, 13, False, 2.0]),
            ("p", [5, 4099, 1001, 1009.0, False]),
            ("minor", [0, -1, 156, 1009, 155.0, True]),
            ("g", [ex['g'][1:], [1, 2, 3, 4, 6], [1.0]*5, [False]*5,
                   [1, 2, 0, 4, 5], [-1]*5, [10**9+1]*5, [1009]*5])]:
        bad.extend(dict(ex, **{k: v}) for v in values)
    for obj in bad:
        try:
            certify(obj)
        except ValueError:
            continue
        raise AssertionError(obj)
    try:
        json.loads('{"n":2, "n":3}', object_pairs_hook=unique)
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate")
    print(len(bad)+1, "invalid records or duplicate fields rejected")
    for n in range(4, 8):
        m = n*(n+3)//2
        w = [1]*m
        A = rows(n, 1009, w)
        assert eliminate(A, 1009)[0] <= m-1-(n-3)
        try:
            certify(dict(n=n, p=1009, g=w, minor=1))
        except ValueError:
            continue
        raise AssertionError("symmetric point")
    print("four symmetric points rejected")
    rng = np.random.default_rng(417)
    tests = 0
    for n in range(2, 7):
        for p in (1031, 4093):
            for trial in range(4):
                w = rng.integers(1, 10**9+1, size=n*(n+3)//2).tolist()
                A = rows(n, p, w)
                assert np.array_equal(A, forward(n, p, w))
                assert eliminate(A[:, :-1], p)[1] == determinant(A, p)
                tests += 1
    print(tests, "irregular inputs matched")


if __name__ == "__main__":
    main()
