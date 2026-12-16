"""Two-mode LOCC calibration; exact rational probabilities and Arb log bounds.
Run with Python 3.12 and python-flint 0.9.0, assertions enabled.
"""
from fractions import Fraction as Q
from itertools import product
from flint import arb, ctx
ctx.prec = 192

def rails(t,n):
    # Pure loss of transmissivity u, then a quantum-limited amplifier G.
    G=1+(1-t)*n
    u=t/G
    signal=u/G**3
    mix=(1-u)*(G-1)/G**3
    success=signal+2*mix
    return success, [(signal+mix/2)/success]+[mix/(2*success)]*3

def beamsplitter(t,n):
    # Directly sum over thermal Fock inputs; moments S_j = sum_k p_k t^k k^j.
    r=t*n/(n+1)
    S0=1/((n+1)*(1-r))
    S1=S0*r/(1-r)
    S2=S0*r*(1+r)/(1-r)**2
    p00=S0
    p01=(1-t)*S1/t
    p10=(1-t)*(S0+S1)
    p11=(t*t*S0-2*t*(1-t)*S1+(1-t)**2*S2)/t
    # Coherence is the product of opposite single-rail coherences.
    C=(t*S0-(1-t)*S1)**2/t
    correct=p11*p00
    flip=p10*p01
    assert correct-flip==C
    total=correct+flip
    return total, [w/(2*total) for w in [correct+C,correct-C,flip,flip]]

def step(probs):
    a,b,c,d=sorted(probs,reverse=True)
    weights=[a*a+d*d,2*a*d,b*b+c*c,2*b*c]
    keep=sum(weights)
    return keep,[w/keep for w in weights]

def direct_step(probs):
    # Bell label 2*x+z: amplitudes (-1)^(i*z) at |i,i xor x>/sqrt(2).
    # Input labels ordered a,d,b,c after a local permutation.
    a,b,c,d=sorted(probs,reverse=True)
    w=[a,d,b,c]
    out=[Q(0)]*4
    for j,k in product(range(4),repeat=2):
        x,z=divmod(j,2)
        y,t=divmod(k,2)
        for m in (0,1):
            amp=[0]*4
            for i,h in product((0,1),repeat=2):
                # local CNOTs from kept pair to measured pair
                if (i^h)==m and (i^x^h^y)==m:
                    amp[2*i+(i^x)]+=(-1)**(i*z+h*t)
            for v,u in product((0,1),repeat=2):
                overlap=amp[v]+(-1)**u*amp[2+(1^v)]
                out[2*v+u]+=w[j]*w[k]*Q(overlap**2,8)
    return sum(out),[p/sum(out) for p in out]

def ball(q):
    return arb(q.numerator)/q.denominator

def H(q):
    return -sum(ball(p)*ball(p).log() for p in q if p)/arb(2).log()

for j in range(1,10):
    t=Q(j,10)
    threshold=t/(1-t)
    for n in (Q(0),threshold/2,threshold,2*threshold,Q(1,2)):
        success,probs=rails(t,n)
        assert (success,probs)==beamsplitter(t,n)
        assert 0<success<=1 and sum(probs)==1
        assert (probs[0]>Q(1,2))==(n<threshold)
        if n==threshold:assert probs[0]==Q(1,2)
        if n==0:assert success==t and probs[0]==1
print('45 exact optical checks including pure loss and the EB threshold')
success,probs=rails(Q(1,2),Q(1,2))
assert success==Q(224,625) and probs==[Q(k,28) for k in (19,3,3,3)]
print('success per two uses:',success,'initial Bell probabilities:',probs)
per_use=success/2
for i in range(3):
    keep,p=step(probs)
    assert direct_step(probs)==(keep,p)
    per_use*=keep/2
    probs=p
    print('round',i+1,'acceptance:',keep,'surviving pairs/use:',per_use)
rate=ball(per_use)*(1-H(probs))
upper=1-arb(3)/2*(arb(3)/2).log()/arb(2).log()
print('hashing rate:',rate)
print('PLOB:',upper)
assert rate>arb('0.0030304') and rate<arb('0.0030305')
assert upper>arb('0.1225562') and upper<arb('0.1225563')

# Deliberately invalid records: a missing optical use, an ignored
# two-pair cost and a spurious noiseless Bell state after postselection.
def valid_record(channel_uses,keep_out,claimed_rate):
    P,q=beamsplitter(Q(1,2),Q(1,2))
    if channel_uses!=2 or keep_out!=q:return False
    yield_per_use=P/channel_uses
    for _ in range(3):
        accept,q=direct_step(q)
        yield_per_use*=accept/2
    return ball(yield_per_use)*(1-H(q))>ball(claimed_rate)

p0=[Q(k,28) for k in (19,3,3,3)]
assert valid_record(2,p0,Q(3,1000))
assert not valid_record(1,p0,Q(3,1000))
assert not valid_record(2,p0,Q(6,1000))
assert not valid_record(2,[1,0,0,0],Q(3,1000))
print('Three faulty records rejected (fixed example only)')
