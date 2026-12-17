"""Negative controls for the scope of the two calculations."""
from energy import bound,table,A
from floor import rows,verify
from contextlib import redirect_stdout
from io import StringIO

def reject(msg,run):
    try:
        with redirect_stdout(StringIO()):
            run()
    except ValueError as exc:
        if str(exc)!=msg: raise
        print('rejected:',msg)
        return
    raise AssertionError('unexpected pass: '+msg)

if __name__=='__main__':
    reject('scope',lambda:bound(table+['0']))
    reject('null seed',lambda:bound(['0']))
    reject('Gram series',lambda:bound(['0','1']))
    reject('insufficient resolution',lambda:bound(table,32))
    reject('missing endpoints',lambda:verify(rows[1:]))
    reject('ordering',lambda:verify(rows[:2]+rows[1:]))
    reject('tangent',lambda:verify(rows[:1]+rows[-1:]))
    reject('tangent',lambda:verify([(0,[1]+[0]*10)]+rows[1:]))
    J,s=bound(table,192)
    if not A('.08119874543731890')<s<A('.08119874543731892'):raise AssertionError
    print('independent mesh 192',s.str(18))
