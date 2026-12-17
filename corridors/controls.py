"""Reject impossible bounds and out-of-domain records; exercise point claims."""
import json
from verify import verify,distinct,Path

data=json.loads(Path(__file__).with_name("claim.json").read_text())
for k,m,p in [(128,64,42),(192,64,75),(256,64,107),(336,90,135)]:
    verify(dict(k=k,m=m,power=p))
bad=[None,[],{},dict(data,unknown=1)]
for key,values in {
    "k":[0,-4,64,255,386,256.0,"256"],
    "m":[0,-4,62,65,256,260,64.0,None],
    "power":[-1,108,255,256,True,1.1],
}.items():
    bad.extend(dict(data,**{key:v}) for v in values)
bad.extend(dict(k=k,m=m,power=p) for k,m,p in [
    (128,64,43),(192,64,76),(336,90,136),(66,64,0)])
for case in bad:
    try:
        verify(case)
    except ValueError:
        continue
    raise RuntimeError(case)
try:
    json.loads('{"k":128,"k":256}',object_pairs_hook=distinct)
except ValueError:
    pass
else:
    raise RuntimeError("duplicate key")
print("four additional certified cases;",len(bad)+1,"rejections")
