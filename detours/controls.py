"""Malformed input and counterfactual score tests."""
import json
from pathlib import Path
from verify import unique, check, scores, edges

v=json.loads(Path(__file__).with_name("sample.json").read_text())
f=v["marked"]
cases=[{},None,dict(v,extra=1),dict(v,side=0),dict(v,side=True),
       dict(v,U=5),dict(v,M=5),dict(v,U=6.0),dict(v,U=4,M=6),
       dict(v,marked=f[:2]),dict(v,marked=f+f),dict(v,marked={})]
for e in [[0,0,"W"],[0,-1,"N"],[0,11,"N"],[11,0,"E"],[12,2,"N"],
          [1.0,0,"N"],[False,1,"E"],[],1,[1,0,None]]:
    cases.append(dict(v,marked=f+[e]))
for case in cases:
    try:
        check(case)
    except ValueError:
        continue
    raise AssertionError(case)
try:
    json.loads('{"U":4,"U":6}',object_pairs_hook=unique)
except ValueError:
    pass
else:
    raise AssertionError("duplicate fields")
print(len(cases)+1,"negative checks")
for m in (1,2,4,13):
    assert scores(m,set())==(0,0)
    assert scores(m,set(edges(m)))==(2*m,2*m)
for transform in (lambda x,y,t:[y,x,"E" if t=="N" else "N"],
                  lambda x,y,t:[11-x-(t=="E"),11-y-(t=="N"),t]):
    assert check(dict(v,marked=[transform(*e) for e in f]))==(6,4)
print("empty, full, reflected and reversed scores passed")
