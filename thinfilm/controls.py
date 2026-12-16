"""Negative controls and exact homogeneity checks."""
import json
from pathlib import Path
from replay import replay, check as integrate
from verify import check

a=json.loads(Path(__file__).with_name('witness.json').read_text())
values=check(json.dumps(a))
for scale in (-2,1,5):
    for k in (1,2):
        b=[0]*(k*(len(a)-1)+1)
        b[::k]=[scale*z for z in a]
        text=json.dumps(b)
        actual=check(text)
        assert actual==replay(text)
        assert actual==(scale**4*k**8*values[0],scale**4*k**12*values[1])
print('Six amplitude and frequency rescalings matched')

assert integrate([0,1])==(16,32)
fake=[-2244,2090,87,10,1]
bad=['bad json','{}','[0]', '[0,0,0]', '[false,1]', '[0,1.0]',
     '[0,1]',json.dumps(fake),json.dumps(a[:-1])]
for routine in (check,replay):
    for text in bad:
        try:
            routine(text)
        except ValueError:
            continue
        raise AssertionError(text)
print(len(bad),'bad inputs or false witnesses rejected in both calculations')
