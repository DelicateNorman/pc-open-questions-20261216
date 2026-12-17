"""Exercise the checker on known gates; no accepted counterexample is assumed."""
from verify import parse, basis_words, common, flags_ok, verify, distinct, json


def identity(m=3):
    return dict(m=m,images=[[[1<<i,0,16]] for i in range(8)],
                flags=[[16,32,64,128] for _ in range(255)])


def phase(m):
    obj=identity(m)
    j=(1<<(m-1))-1
    obj["images"][0]=[[1,1,8],[1,j,-8],[17,1,8],[17,j,8]]
    return obj


def outside():
    obj=identity()
    # T H T on qubit 0. X -> Z/sqrt(2)+(X-Y)/2, Z -> (X+Y)/sqrt(2).
    obj["images"][0]=[[16,1,8],[16,3,-8],[1,0,8],[17,2,-8]]
    obj["images"][4]=[[1,1,8],[1,3,-8],[17,1,8],[17,3,8]]
    return obj


def reject(callback,reason):
    try:
        callback()
    except ValueError as e:
        if reason not in str(e):
            raise
        return
    raise RuntimeError("should reject: "+reason)


for obj in [identity(),phase(3),phase(17),phase(103)]:
    g,h=parse(obj)
    words=basis_words(g,h)
    flags_ok(words,obj["flags"],h)
    if common(words) is None:
        raise ArithmeticError("missed diagonal gate")
    reject(lambda:verify(obj),"generalized semi-Clifford")
print("four hierarchy controls including exponent 103, all 255 flags each; all GSC")

obj=outside()
g,h=parse(obj)
words=basis_words(g,h)
if common(words) is not None:
    raise ArithmeticError("spurious input basis")
reject(lambda:verify(obj),"flag fails")
print("T H T tensor identity: no common basis, supplied finite-level certificate rejected")

for F in ([0,2,4,8],[1,2,3,8],[16,1,4,8],[256,2,4,8],[True,2,4,8]):
    test=identity()
    test["flags"][0]=F
    reject(lambda:verify(dict(outside(),flags=test["flags"])),"dependent or noncommuting")
for m in (False,2,104,4.5):
    reject(lambda:verify(identity(m)),"root exponent")
for term in ([256,0,1],[1,4,16],[1,0,-17],[1,0,0],[1,-2,16]):
    v=identity()
    v["images"][0]=[term]
    reject(lambda:verify(v),"noncanonical term")
v=identity()
v["images"][0]=[[1,0,16],[1,0,8]]
reject(lambda:verify(v),"noncanonical term")
for term in ([1,0,15],[1,2,16],[17,0,16]):
    v=identity()
    v["images"][0]=[term]
    reject(lambda:verify(v),"Hermitian involution")
v=identity()
v["images"][0]=v["images"][1]
reject(lambda:verify(v),"Pauli relations")
reject(lambda:verify({}),"fields")
reject(lambda:verify(dict(outside(),flags=[])),"255 flags")
reject(lambda:json.loads('{"m":4,"m":3}',object_pairs_hook=distinct),"duplicate field")
print("22 additional malformed or inconsistent inputs rejected")
