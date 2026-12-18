from pathlib import Path
import json
from verify import test

raw = Path(__file__).with_name("parameters.json").read_text()
doc = json.loads(raw)
test(raw)
bad = ["{}", raw.replace('"eta":', '"eta":"1/5","eta":')]
for key, val in [
    ("log_inverse_gap", True),
    ("log_inverse_gap", 15),
    ("radial_min", "43/50"),
    ("belt_max", "11/20"),
    ("epsilon", "1/6"),
    ("eta", "1/10"),
    ("eta", "1/1000"),
    ("bulge", "1/3"),
    ("bulge", "1/2"),
    ("epsilon", "1/1000"),
]:
    d = dict(doc)
    d[key] = val
    bad.append(json.dumps(d))
for row in bad:
    try:
        test(row)
    except ValueError:
        continue
    raise RuntimeError("unexpected pass")
print("rejected", len(bad))
