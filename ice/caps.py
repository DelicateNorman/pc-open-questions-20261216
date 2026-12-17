"""Test terminal pieces of the reduction without assuming any numeric lower cutoff."""

from random import Random


def shores(n, E):
    # Count crossing edge copies on each vertex bipartition.
    masks = [(1 << a) | (1 << b) for a, b in E]
    out = []
    for k in range(1, 1 << (n - 1)):
        size = sum(bool(k & m) and bool(m & ~k) for m in masks)
        if size == 0:
            return None
        if size == 2:
            out.extend((k, ((1 << n) - 1) ^ k))
    return set(out)


def test(n, E, b):
    assert n >= 3 * b
    cuts = shores(n, E)
    if not cuts or any(b <= k.bit_count() <= n - b for k in cuts):
        return False
    small = [k for k in cuts if k.bit_count() < b]
    groups = [k for k in small if not any(k != j and k & j == k for j in small)]
    owner = {}
    for t, k in enumerate(groups):
        for i in range(n):
            if k >> i & 1:
                assert i not in owner
                owner[i] = t
    left = [i for i in range(n) if i not in owner]
    assert left
    ports = [[] for _ in groups]
    links = []
    for i, j in E:
        if i in owner and j in owner:
            assert owner[i] == owner[j]
        elif i in owner:
            ports[owner[i]].append(left.index(j))
        elif j in owner:
            ports[owner[j]].append(left.index(i))
        else:
            links.append((left.index(i), left.index(j)))
    assert all(len(v) == 2 for v in ports)
    assert shores(len(left), links + ports) == set()
    return len(groups)


if __name__ == "__main__":
    gen = Random(29726)
    for n, b in [(6, 2), (9, 3), (12, 4)]:
        seen = groups = 0
        for trial in range(200 if n < 12 else 60):
            stubs = list(range(n)) * 4
            gen.shuffle(stubs)
            score = test(n, list(zip(stubs[::2], stubs[1::2])), b)
            seen += bool(score)
            groups += score
        print("n, test cutoff, terminals with cuts, shores", n, b, seen, groups)
        assert seen > 0
    # A four-terminal core with a loop cap at every vertex.
    edges = [(i, (i + 1) % 4) for i in range(4)] * 2
    # Use degree six so each core vertex can take an additional pair.
    for i in range(4):
        edges += [(i, 4 + i)] * 2 + [(4 + i, 4 + i)] * 2
    assert test(8, edges, 2) == 4
    print("four degree-six loop caps in one terminal passed")
