"""Test bad vector data and accepted rescalings against the exact checker."""

from verify import check
from pathlib import Path
import json

z = json.loads(Path(__file__).with_name("energy.json").read_text())
expect = check(json.dumps(z))


def test(x):
    return check(json.dumps(x))


assert (
    test(
        dict(
            z,
            block=[-3 * w for w in z["block"]],
            majorant=[2 * w for w in z["majorant"]],
        )
    )
    == expect
)
assert test(dict(z, left=[13, 10], right=[4, 3]))[2:] == expect[2:]

bad = ["[]", "null", "{}", "{", '{"size":10,' + json.dumps(z)[1:]]
for key in z:
    bad.append(json.dumps({i: v for i, v in z.items() if i != key}))
    bad.append(json.dumps(dict(z, **{key: True})))
for k, val in [
    ("left", [13072, 10000]),
    ("right", [13098, 10000]),
    ("left", [1, 0]),
    ("right", [1.31, 1]),
    ("left", [2, 1]),
    ("block", z["block"][1:]),
    ("block", [0] * 1024),
    ("block", [1] * 1024),
    ("majorant", z["majorant"] + [1]),
    ("majorant", [1] * 1023),
    ("majorant", [1] + z["majorant"][1:]),
    ("majorant", [0] + z["majorant"][1:]),
    ("block", [10**80] + z["block"][1:]),
    ("size", 14),
    ("tag", 3),
]:
    bad.append(json.dumps(dict(z, **{k: val})))
for raw in bad:
    try:
        check(raw)
    except ValueError:
        continue
    raise AssertionError(raw[:80])
print(
    len(bad),
    "corrupt or false certificates rejected; rescaling and wider bounds passed",
)
