"""Deliberately corrupt the finite input, including the tilt endpoints."""

from copy import deepcopy
from pathlib import Path
import json
from verify import verify

raw = Path(__file__).with_name("certificate.json").read_text()
verify(raw)
doc = json.loads(raw)
bad = ["{}", raw.replace('"bins":', '"bins":10,"bins":')]
for name in doc:
    d = deepcopy(doc)
    del d[name]
    bad.append(json.dumps(d))
    if isinstance(doc[name], dict):
        for k in doc[name]:
            d = deepcopy(doc)
            d[name][k] = "2" if k == "base" else d[name][k] + 1
            bad.append(json.dumps(d))

for k, v in (
    ("sparse", "3/10"),
    ("dense", "2/5"),
    ("root", "708819192616378/2038051653120000"),
    ("bins", True),
    ("schema", "squarebias-2"),
):
    d = deepcopy(doc)
    d[k] = v
    bad.append(json.dumps(d))

for x in bad:
    try:
        verify(x)
    except ValueError:
        continue
    raise RuntimeError("Bad certificate accepted")
print("rejected", len(bad))
