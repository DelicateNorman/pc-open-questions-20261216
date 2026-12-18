"""Construct a finite rational cover for verify.py."""

from verify import row, certify, BOUND, TARGET
import json


def build(depth=32):
    leaves = []

    def split(i, j, low, high):
        box = [i, j, low, high]
        if row(box, depth) < BOUND:
            leaves.append(box)
            return
        span = 1 / low - (1 / high if high else 0)
        if j - i > 1 and (span < 0.003 * (j - i) or low == high):
            mid = (i + j) // 2
            split(i, mid, low, high)
            split(mid, j, low, high)
        else:
            assert low != high
            mid = (2 * low * high) // (low + high) if high else 2 * low
            split(i, j, low, mid)
            split(i, j, mid + 1, high)

    split(540, TARGET, 3, 0)
    data = {"depth": depth, "leaves": leaves}
    certify(data, quiet=True)
    return data


if __name__ == "__main__":
    data = build()
    print('{"depth":' + str(data["depth"]) + ',"leaves":[')
    print(",\n".join(json.dumps(x) for x in data["leaves"]))
    print("]}")
