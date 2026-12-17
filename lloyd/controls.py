"""Negative controls and point/interval checks. No rejection implies a disproof."""
from pathlib import Path
import json
from verify import verify, distinct


def main():
    ref = json.loads(Path(__file__).with_name("band.json").read_text())
    for a in (2, 3, 4):
        verify(dict(ref, a_min=[a,1], a_max=[a,1], gap=[1,50], pieces=1))
    bad = [dict(ref, **changes) for changes in (
        dict(pieces=0), dict(pieces=-1), dict(angles=True), dict(angles=1.0),
        dict(angles=9000), dict(a_min=[0,1]), dict(a_min=[-1,1]), dict(a_min=[4,1]),
        dict(a_max=[1,0]), dict(a_max=[3]), dict(a_max=[301,3]),
        dict(a_max=[3,True]), dict(gap=[0,1]), dict(gap=[-1,10]),
        dict(gap=0.01), dict(t=1), dict(p=[1,2]), dict(extra=0),
        # Well-formed but beyond the bound, or too coarse to certify.
        dict(gap=[1,20]), dict(angles=1), dict(pieces=1),
        dict(a_min=[1,1], a_max=[1,1], pieces=1)
    )]
    bad += [{}, [], None]
    for case in bad:
        try:
            verify(case)
        except ValueError:
            continue
        raise RuntimeError(case)
    try:
        json.loads('{"gap":[1,10],"gap":[1,100]}', object_pairs_hook=distinct)
    except ValueError:
        pass
    else:
        raise RuntimeError("duplicate field")
    print("certified 3 additional point claims; rejected", len(bad)+1, "inputs")


if __name__ == "__main__":
    main()
