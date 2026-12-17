"""Build the finite example; check boundaries and reject corrupted claims."""
import json
from check import verify,fields
from exact import ratios
from fractions import Fraction

def case(D,L,q):
    return dict(D=D,L=L,rank=D**(L//4+1),Q_num=q.numerator,Q_den=q.denominator)

if __name__=='__main__':
    for D,L in [(2,2),(3,2),(2,10),(3,10),(3,6)]:
        q=ratios(L,2*L,D)[0]
        r=case(D,L,q)
        verify(r)
        print('accepted D,L',D,L,'rank',r['rank'])
    with open('sample.json','w') as f:
        json.dump(r,f,indent=2)
        f.write('\n')
    bad=[dict(r,**{key:v}) for key,v in (
        ('D',True),('L',6.0),('L',0),('L',5),('L',12),('D',4),('D',2),
        ('rank',27),('rank',3),('Q_num',0),('Q_den',0),('extra',1))]
    bad.extend({k:v for k,v in r.items() if k!=key} for key in r)
    bad.append(dict(r,Q_num=2*r['Q_num'],Q_den=2*r['Q_den']))
    for wrong in [ratios(6,12,3,gaussian=True)[0],ratios(6,12,3,omit_idle=True)[0],
                  q+Fraction(1,10**50),ratios(6,11,3)[0]]:
        assert wrong!=q
        bad.append(case(3,6,wrong))
    for b in bad:
        try:verify(b)
        except ValueError:continue
        raise RuntimeError('incorrect acceptance')
    try:json.loads('{"D":3,"D":2}',object_pairs_hook=fields)
    except ValueError:pass
    else:raise RuntimeError('duplicate field')
    print('rejected',len(bad)+1,'including Gaussian, idle wires, last-layer and 10^-50 changes')
