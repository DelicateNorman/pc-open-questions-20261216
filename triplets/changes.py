"""Explicit three-source changes to two published linear examples; see examples.md."""


def three_sheet():
    out = []
    for h in range(2):
        for s, code in zip([0, 1, 2, 4, 5, 8], [7, 6, 4, 5, 1, 3]):
            M = []
            for a in range(13):
                bit = (code >> a) & 1
                for x in range(3):
                    b = (2 * a + s) % 13
                    c = (h - 3 * a - s) % 13
                    M.append(
                        (
                            a + 13 * x,
                            39 + b + 13 * ((x + bit + h) % 3),
                            78 + c + 13 * ((x + bit + 2 * h) % 3),
                        )
                    )
            out.append(M)
    return out


def flip(M, old, new):
    m = len(M)
    assert all(len(set(p)) == m for p in zip(*M))
    assert len(old) == len(new) == 3 and set(old) <= set(M)
    assert not set(new) & set(M)
    E = (set(M) - set(old)) | set(new)
    assert len(E) == m
    holes = [set(p) - set(q) for p, q in zip(zip(*M), zip(*E))]
    assert list(map(len, holes)) == [0, 0, 1]
    return holes[-1].pop()


if __name__ == "__main__":
    H = three_sheet()
    assert len(set(sum(H, []))) == 468
    new = [(0, 70, 87), (3, 60, 107), (31, 40, 99)]
    assert all(e in H[i] for e, i in zip(new, (10, 8, 9)))
    assert flip(H[5], [(0, 60, 96), (3, 40, 87), (31, 70, 107)], new) == 96
    print("117 paths: missing 96, repeated 99")

    M = list(zip(range(8), [0, 2, 3, 1, 5, 7, 4, 6], [7, 3, 1, 6, 2, 0, 5, 4]))
    assert (
        flip(M, [(0, 0, 7), (1, 2, 3), (4, 5, 2)], [(0, 2, 2), (1, 5, 1), (4, 0, 3)])
        == 7
    )
    print("24 paths: missing symbol 7, repeated symbol 1")
