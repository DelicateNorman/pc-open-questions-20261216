"""Damaged numerical records and input domain checks."""

import json
from pathlib import Path
from copy import deepcopy
from verify import verify, expected

original = Path(__file__).with_name("cases.json").read_text()
verify(original)
rows = json.loads(original)
bad = [None, [], rows[1:], rows[::-1]]
for i in range(len(rows)):
    for j in range(5):
        altered = deepcopy(rows)
        altered[i][j] += 1
        bad.append(altered)
altered = deepcopy(rows)
altered[0][0] = True
bad.append(altered)
for case in bad:
    try:
        verify(json.dumps(case))
    except ValueError:
        continue
    raise ArithmeticError("invalid record accepted")
for p, q in [(0, 1), (1, 1)]:
    try:
        expected(3, 2, p, q)
    except ValueError:
        continue
    raise ArithmeticError("invalid bias")
print("rejected", len(bad), "records and 2 invalid biases")
