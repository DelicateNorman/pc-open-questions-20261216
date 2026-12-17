"""Deliberately invalid claims, including wrong switch words and small tolerances."""
from verify import verify,distinct,Path,json

cases=json.loads(Path(__file__).with_name("examples.json").read_text())
first=cases[0]
bad=[None,{},[],dict(first,alpha=1)]
for key,values in {
    "N":[0,True,4097,3.5],"real":[[1,1],[1,0],[1,-1],[],0.1],
    "imag":[[0,1],[99,100],[True,2],[1,1]],
    "word":["RRD","D",None],"gap":[[0,1],[1,1]],"hi":[[-9,1000],[0,-1]],
    "lo":[[1,1],[290585,10**7]],"residual":[[0,1],[1,100]]
}.items():
    bad.extend(dict(first,**{key:v}) for v in values)
for c in cases:
    for word in ("RDR","DRD","DDR","RDD","DDD"):
        if word!=c["word"]:bad.append(dict(c,word=word))
for case in bad:
    try:
        verify(case)
    except ValueError:
        continue
    raise RuntimeError(case)
try:
    json.loads('{"N":800,"N":1}',object_pairs_hook=distinct)
except ValueError:
    pass
else:
    raise RuntimeError("duplicate field")
print(len(bad)+1,"invalid claims rejected")
