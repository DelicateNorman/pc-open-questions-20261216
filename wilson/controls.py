"""Reject plausible wrong certificates and targets. Run with assertions enabled."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json,contextlib,io
import verify as V

def reject(label,fn):
    try:
        with contextlib.redirect_stdout(io.StringIO()):fn()
    except ValueError as err:
        print('rejected',label,':',err)
        return
    raise RuntimeError('unexpected pass: '+label)

data=V.read('witness.json')
with TemporaryDirectory() as folder:
    p=Path(folder)/'test.json'
    for label,records in [('no outer endpoint',data[:-1]),('duplicate nodes',data[:2]+data[1:]),('fractional entry',[[0,[1.5]*60]]+data[1:])]:
        p.write_text(json.dumps(records))
        reject(label,lambda:V.read(p))
old=V.V0
V.V0=V.arb('1.1')
reject('wrong perturbation norm at 3/5',lambda: V.coeffs(V.arb(3)/5))
V.V0=old
mats=V.matrices()
reject('no interior nodes',lambda:V.lower([data[0],data[-1]],mats))
reject('wrong central vector',lambda:V.lower([[0,[1]+[0]*59]]+data[1:],mats))
reject('stale trial at outer endpoint',lambda:V.lower(data[:-1]+[[600000,data[0][1]]],mats))
V.LOW=V.arb('1.0203726704')
reject('target above trial',lambda:V.lower(data,mats))
V.LOW=V.arb('1.0203726701')
first=V.lower(data,mats)
V.HIGH=V.arb('1.0203726700')
reject('upper target below certified lower',lambda:V.upper(first))
V.HIGH=V.arb('1.0203726703')
V.upper(first)
print('valid controls passed')
