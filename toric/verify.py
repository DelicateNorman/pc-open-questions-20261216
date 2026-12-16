"""Check the n=6 census. No answer key is used to prove a rank."""
import argparse
from collections import Counter
import json
from multiprocessing import Pool
from algebra import verify_five
from residue import test_zero
from lattice import HERE, demand, read_cases

def run(item):
    key,X,settings=item
    if settings is None:
        result=test_zero(X)
        demand(result==0,f'{key}: modular test inconclusive ({result})')
    else:
        reverse,unit,cap,flip=settings
        demand(type(flip) is bool,'bad coordinate permutation')
        if flip:
            X=[v[::-1] for v in X]
        result=verify_five(X,reverse,unit,cap)
    return key,result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('classes',nargs='*')
    parser.add_argument('--jobs',default=1,type=int)
    parser.add_argument('--part',choices=['all','modular','symbolic'],default='all')
    parser.add_argument('--verbose',action='store_true')
    args=parser.parse_args()
    data=read_cases()
    settings=json.loads((HERE/'settings.json').read_text())
    demand(settings.keys()<=data.keys(),'extra classes')
    keys=args.classes or sorted(data)
    demand(len(keys)==len(set(keys)) and set(keys)<=data.keys(),'duplicate or unknown ID')
    todo=[(k,data[k][1],settings.get(k)) for k in keys
          if args.part=='all' or (k in settings)==(args.part=='symbolic')]
    demand(bool(todo),'empty selection')
    counts=Counter()
    with Pool(args.jobs) as pool:
        for i,(key,value) in enumerate(pool.imap_unordered(run,todo),1):
            counts[value]+=1
            if args.verbose:
                print(key,value,flush=True)
            elif i%1000==0 or (args.part=='symbolic' and i%25==0):
                print(i,'of',len(todo),flush=True)
    print('Verified',sum(counts.values()),'classes. N3 counts:',sorted(counts.items()))

if __name__=='__main__':
    main()
