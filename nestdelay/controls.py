from copy import deepcopy
from pathlib import Path
import json
from verify import verify

data = json.loads(Path(__file__).with_name("values.json").read_text())
verify(json.dumps(data))
cases = [data[:5], data[::-1], {}, None]
for i in range(6):
    for j in range(6):
        bad = deepcopy(data)
        bad[i][j] = True if j == 0 else "0"
        cases.append(bad)
for b in cases:
    try:
        verify(json.dumps(b))
    except ValueError:
        continue
    raise RuntimeError("accepted altered table")
print("rejected", len(cases))
