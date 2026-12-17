"""Invalid data and true symmetries of the certificate."""

import json
from pathlib import Path
from verify import verify

raw = Path(__file__).with_name("rays.json").read_text()
data = json.loads(raw)
ref = verify(raw)
for rank in data:
    scaled = json.loads(raw)
    scaled[rank] = [[j, [-2 * a for a in v]] for j, v in reversed(data[rank])]
    alt = verify(json.dumps(scaled))
    assert alt[int(rank)][:4] == ref[int(rank)][:4]
    assert [4 * w for w in reversed(alt[int(rank)][4:])] == ref[int(rank)][4:]

bad = ["{", '{"2":null,' + raw[1:], "[]", "null", "{}"]
for k, rows in data.items():
    for change in (rows[:-1], rows + rows[:1], rows[1:] + rows[1:2], None):
        bad.append(json.dumps(dict(data, **{k: change})))
    for change in (
        [30, [1]],
        [-1, [1]],
        [True, [1, 1]],
        [0, [1.0]],
        [0, [True]],
        [0, [10**7]],
        [4, [1]],
        [0, [0]],
        7,
    ):
        bad.append(json.dumps(dict(data, **{k: [change] + rows[1:]})))
    for i, (label, v) in enumerate(rows):
        z = json.loads(raw)
        z[k][i][1] = [0] * len(v)
        bad.append(json.dumps(z))
    # Replace the large leading direction with a coordinate vector.
    one = [1] + [0] * (len(rows[0][1]) - 1)
    bad.append(json.dumps(dict(data, **{k: [[rows[0][0], one]] + rows[1:]})))

for v in bad:
    try:
        verify(v)
    except ValueError:
        continue
    raise AssertionError(v[:210])
print("rejected", len(bad), "accepted rankwise sign, scale and order controls")
