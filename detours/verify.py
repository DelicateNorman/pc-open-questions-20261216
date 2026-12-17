"""Check exact finite scores for the reflected dual square. No limit inference."""
import argparse
from collections import deque
import json
from pathlib import Path


def edges(m):
    for x in range(m+1):
        for y in range(m+1):
            if x < m:
                yield x,y,"E"
            if y < m:
                yield x,y,"N"


def scores(m, marked):
    # Unrestricted: forward cost one minus mark, reverse cost zero.
    dist = {(0,0):0}
    queue = deque([(0,0)])
    while queue:
        x,y = queue.popleft()
        for dx,dy,tag in ((1,0,"E"),(0,1,"N"),(-1,0,None),(0,-1,None)):
            u,v = x+dx,y+dy
            if not (0<=u<=m and 0<=v<=m):
                continue
            cost = int(tag is not None and (x,y,tag) not in marked)
            cand = dist[x,y]+cost
            if cand < dist.get((u,v),2*m+1):
                dist[u,v] = cand
                (queue.append if cost else queue.appendleft)((u,v))
    # Monotone: dynamic program over the last step.
    dp = [0]*(m+1)
    for x in range(m+1):
        for y in range(m+1):
            dp[y] = max(dp[y]+int((x-1,y,"E") in marked) if x else 0,
                        dp[y-1]+int((x,y-1,"N") in marked) if y else 0)
    return 2*m-dist[m,m], dp[m]


def unique(items):
    out = dict(items)
    if len(items)!=len(out):
        raise ValueError("duplicate key")
    return out


def check(case):
    if type(case) is not dict or set(case)!={"side","marked","U","M"}:
        raise ValueError("expected side, marked, U, M")
    m = case["side"]
    if type(m) is not int or not 1<=m<=512:
        raise ValueError("side out of range")
    if type(case["marked"]) is not list:
        raise ValueError("expected a list of marked edges")
    f = set()
    for row in case["marked"]:
        if type(row) is not list or len(row)!=3:
            raise ValueError("expected edge triple")
        x,y,t = row
        if (type(x) is not int or type(y) is not int or t not in ("E","N")
            or not 0<=x<=m-(t=="E") or not 0<=y<=m-(t=="N") or (x,y,t) in f):
            raise ValueError("invalid or duplicate edge")
        f.add((x,y,t))
    u,v = scores(m,f)
    if any(type(case[k]) is not int for k in ("U","M")) or (case["U"],case["M"])!=(u,v):
        raise ValueError("incorrect finite scores")
    return u,v


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("file",type=Path,nargs="?",default=Path(__file__).with_name("sample.json"))
    try:
        u,v = check(json.loads(cli.parse_args().file.read_text(),object_pairs_hook=unique))
    except (OSError,ValueError) as exc:
        cli.error(str(exc))
    print("U",u,"M",v,"difference",u-v)
