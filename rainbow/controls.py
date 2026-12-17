"""Negative checks on finite-time records and the partial trace."""
from finite import verify,entropy,Mat
from contextlib import redirect_stdout
from io import StringIO
import json
rows=json.load(open('samples.json'))
def fails(f,*a):
    try: f(*a)
    except ValueError: return 1
    raise RuntimeError('accepted invalid control')
cases=[[],[4,1,1,1,1],[True,1,4,20,0,10**6],[4,0,3,20,0,100],
       [4,1,0,20,0,100],[3,1,10,12,0,1],[4,1,4,1,0,10**6],
       [2,1,1,16,0,10**6],[4,1,4,25,3,2],[4,1,4,25,'x',4],
       [4,1,13,18,374830,374840],[4,1,13,18,375000,600000]]
for l,p,q,N,lo,hi in rows: cases.append([l,p,q,N,hi,hi+100000])
n=sum(fails(verify,row) for row in cases)
Z=Mat(2,2)
for A in [Z,Mat([[1,1],[0,1]]),Mat([[2,1],[1,2]]),Mat([[2,0],[0,-1]])]:
    n+=fails(entropy,A,Z)
with redirect_stdout(StringIO()):verify(rows[2])
print(n,'rejections; one valid crossing record')
