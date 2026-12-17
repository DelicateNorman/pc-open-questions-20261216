from verify import verify,unique
from fractions import Fraction as F
from pathlib import Path
import json

case=json.loads(Path(__file__).with_name("window.json").read_text())
bad=[None,[],{},dict(case,x=4)]
for k,items in {"claim":["2/121","0",0,"3/2","-1","1/0","1e-2"],
                "length":[True,4,17,"10"],
                "weight":["1/1000","1","0",0.17],
                "inverse_temperature":["90","0",-1]}.items():
    bad.extend(dict(case,**{k:x}) for x in items)
for c in bad:
    try:
        verify(c)
    except ValueError:
        continue
    raise AssertionError(c)
try:
    json.loads('{"length":10,"length":8}',object_pairs_hook=unique)
except ValueError:
    pass
else:
    raise AssertionError
print(len(bad)+1,"negative checks")
assert verify(dict(case,length=8,claim="1/100",weight="1/10"))[2]==F(401,40000)
print("independent length-eight certificate passed")
