"""Rebuild the unlabelled input from Stepniczka & Kotlewski, Zenodo 24211100.

Pass toricpf-data-1.0.0-h11_6.tar.gz as the only argument.
Only the class name, representative number and ordered vertices are retained.
"""
import gzip
import hashlib
import json
from pathlib import Path
import sys
import tarfile

ARCHIVE_SHA='8f18a7eb6a5343698b84ec3dc927cfc0a81062cb1454b792bd5d868c81bd701d'

def extract(path):
    with path.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=ARCHIVE_SHA:
            raise ValueError('not the pinned h11_6 archive')
    with tarfile.open(path,'r:gz') as archive:
        with gzip.GzipFile(fileobj=archive.extractfile('h11_6/classes.jsonl.gz')) as f:
            for line in f:
                x=json.loads(line)
                poly,=x['polytopes']
                if x['h11']!=6 or x['representative']!=poly['index'] or poly['lattice_index']!=1:
                    raise ValueError('unexpected class')
                yield [x['glsm_id'],poly['index'],poly['vertices']]

if __name__=='__main__':
    rows=sorted(extract(Path(sys.argv[1])))
    if len(rows)!=16608 or len(set(r[0] for r in rows))!=len(rows):
        raise ValueError('wrong class count')
    data=''.join(json.dumps(x,separators=(',',':'))+'\n' for x in rows).encode()
    print('Canonical uncompressed SHA-256:',hashlib.sha256(data).hexdigest())
    here=Path(__file__).resolve().parent
    dest=here/'classes.jsonl.gz'
    if dest.exists():
        if gzip.decompress(dest.read_bytes())!=data:
            raise ValueError('class input mismatch')
        print('Existing input verified')
    else:
        dest.write_bytes(gzip.compress(data,mtime=0))
        print('Wrote',len(rows),'classes')
