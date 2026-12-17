"""The checker must distinguish a range certificate from a numerical guess."""

from verify import check
import json

good = {
    "through": 3,
    "brackets": [[1, 250000000000], [2, 281250000000], [3, 292968750000]],
    "next_misses": False,
}
assert check(json.dumps(good)) == (3, [1, 18, 300, 4894])
assert check(json.dumps(dict(good, brackets=[[2, 281250000000]])))[0] == 3
bad = ["{", "null", "[]", "{}", '{"through":3,' + json.dumps(good)[1:]]
for x in [False, 0, -1, 1025, "4", 2.5, None]:
    bad.append(json.dumps(dict(good, through=x)))
for v in [
    [],
    None,
    [[1]],
    [[0, 1]],
    [[2, True]],
    [[True, 250000000000]],
    [[3, 292968750001]],
    [[3, 292968749999]],
    [[5, 1]],
    [[2, 281250000000]] * 2,
]:
    bad.append(json.dumps(dict(good, brackets=v)))
bad.extend(json.dumps(dict(good, next_misses=z)) for z in [True, 0, "False"])
bad.append(json.dumps(dict(good, extra="noise")))
for raw in bad:
    try:
        check(raw)
    except ValueError:
        continue
    raise AssertionError(raw)
print(
    len(bad),
    "invalid certificates rejected; correct full and partial brackets accepted",
)
