from fractions import Fraction as F
from pathlib import Path
from random import Random
from verify import check, read, moments
from tilt import tilted


def reject(obj):
    try:
        check(obj)
    except ValueError:
        return 1
    raise AssertionError("bad certificate passed")


if __name__ == "__main__":
    total = 0
    for obj in read(Path(__file__).with_name("cells.json")):
        result = check(obj)
        for change in (
            {"r": [0, 1]},
            {"r": [1, 1]},
            {"r": [True, 4]},
            {"delays": [1]},
            {"delays": [1, 0]},
            {"shortcut": [0, 1]},
            {"affinity_below": [1, 1]},
            {"third_below": [0, 1]},
            {"third_below": [result.numerator - 1, result.denominator]},
            {"extra": True},
            {"delays": [1, 1]},
            {"r": [999, 1000]},
        ):
            total += reject(obj | change)
        assert check(obj | {"delays": [k * 17 for k in obj["delays"]]}) == result
    print("rejected", total, "and checked time rescaling")
    rng = Random(101)
    cases = 0
    for n in range(2, 14):
        for r in [F(1, 5), F(11, 13), F(999, 1000)]:
            for d in [F(0), F(9, 100), F(10)]:
                w = [rng.randint(1, 40) for _ in range(n)]
                a, b, g = moments(r, d, w)
                c = (1 + r**n) / (1 - r**n)
                z = c * c - 1
                v = (
                    g / a**3
                    - 3 * b / a**2
                    + 2
                    + 3 * z * (b / a**2 - 1)
                    + z * (3 * z + 2)
                ) / c**2
                assert v == tilted(r, d, w)
                if not d:
                    assert v > 0
                cases += 1
    print("additional rational comparisons", cases)
