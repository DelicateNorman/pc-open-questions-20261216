"""Independent seed checks and arithmetic boundary tests for the family."""

from graft import family, seed, slopes
from holes import holes
from verify import verify


def partitions(H):
    m = len(H[0])
    expected = set(range(m))
    for M in H:
        assert len(M) == m and all(set(L) == expected for L in zip(*M))
    for j in range(3):
        assert len({tuple(e[:j] + e[j + 1 :]) for M in H for e in M}) == m * len(H)


if __name__ == "__main__":
    A = seed(5, range(4))
    for p, T in [
        (5, A),
        (11, slopes(11, [1, 2, 3, 7])),
        (13, slopes(13, [1, 2, 3, 5])),
    ]:
        m = len(T[0])
        partitions(T)
        assert verify(dict(labels=T)) == (m, 4)
        shift = int(p != 5)
        assert all((sum(e) + 3 * shift) % p == 0 for M in T for e in M)
        v = holes(T)
        print("seed", m, "partial matchings", sum(v.values()))
    assert verify(dict(labels=family(14))) == (14, 4)
    for m in range(5, 201):
        valid = any(
            m == 5 + 9 * i + 11 * j
            for i in range(m // 9 + 1)
            for j in range(m // 11 + 1)
        )
        if m >= 85:
            assert valid
        try:
            G = family(m)
        except ValueError:
            assert not valid
            continue
        assert valid and len(G) == 4 and len(G[0]) == m
        partitions(G)
    print(
        "First graft passed direct defect count; sizes 5..200 checked for availability and label structure."
    )
