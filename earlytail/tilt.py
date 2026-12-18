"""Independent nearest-neighbor continuants with a tilted shortcut."""

from pathlib import Path
from verify import params, check, read


def tilted(r, d, m):
    def path(a):
        prev = [0] * 4
        cur = [1, 0, 0, 0]
        for v in a:
            nxt = [
                (1 + r) * cur[i] - r * prev[i] + (v * cur[i - 1] if i else 0)
                for i in range(4)
            ]
            prev, cur = cur, nxt
        return cur

    rho = r ** len(m)
    P = path(m[1:])
    left = path(m[1:-1])
    right = path(m[2:])
    f = []
    for j in range(4):
        num = (
            (1 + r) * P[j]
            - r * (left[j] + right[j])
            + (m[0] * P[j - 1] if j else -1 - rho)
        )
        f.append(
            (num / (1 - rho) - sum(d * P[i] * f[j - i] for i in range(1, j + 1)))
            / (1 + d * P[0])
        )
    assert f[0] == 0 and f[1] > 0
    c = (1 + rho) / (1 - rho)
    return 3 * c * c - 1 - 6 * c * f[2] / f[1] ** 2 + 6 * f[3] / f[1] ** 3


if __name__ == "__main__":
    for obj in read(Path(__file__).with_name("cells.json")):
        q = check(obj)
        assert q == tilted(*params(obj))
        print(
            len(obj["delays"]),
            "exact equality; numerator and denominator bits",
            abs(q.numerator).bit_length(),
            q.denominator.bit_length(),
        )
