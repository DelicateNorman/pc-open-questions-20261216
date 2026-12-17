"""Gate tensor graph and its face graph. Open sides, alternating layers from odd bonds."""
from collections import defaultdict, deque

outside=('outside',)
def top(i):
    return ('top',i)

def build(L,T):
    if L<2 or L%2 or T<1:
        raise ValueError('positive layers and even length >= 2 required')
    # Return (primal endpoint 1, primal endpoint 2, two incident faces, edge type).
    last={}
    gap={i:outside for i in range(L+1)}
    edges=[]
    for t in range(1,T+1):
        for i in range(1 if t%2 else 2,L,2):
            a,b=('a',i,t),('b',i,t)
            for site in (i,i+1):
                if site in last:
                    edges.append((last[site],a,gap[site-1],gap[site],'wire'))
                last[site]=b
            edges.append((a,b,gap[i-1],gap[i+1],'bridge'))
            gap[i]=(i,t)
    for site in range(1,L+1):
        edges.append((last[site],top(site),gap[site-1],gap[site],'pin'))
    return edges,gap[L//2]

def shortest(edges,start):
    adj=defaultdict(list)
    for _,_,a,b,_ in edges:
        adj[a].append(b)
        adj[b].append(a)
    q=deque([(start,0)])
    seen={start}
    while q:
        u,l=q.popleft()
        if u==outside:
            return l
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append((v,l+1))
    raise ValueError('disconnected')

def cut_by_flow(edges,L):
    """Independent unit-capacity maximum flow on the original strip; glue each bank."""
    def node(u):
        if u[0]=='top':
            return 'A' if u[1]<=L//2 else 'B'
        return u
    capacity=defaultdict(lambda: defaultdict(int))
    for a,b,*_ in edges:
        u,v=node(a),node(b)
        capacity[u][v]+=1
        capacity[v][u]+=1
    value=0
    while True:
        parents={'A':None}
        q=deque(['A'])
        while q and 'B' not in parents:
            u=q.popleft()
            for v,c in capacity[u].items():
                if c>0 and v not in parents:
                    parents[v]=u
                    q.append(v)
        if 'B' not in parents:
            return value
        v='B'
        while v!='A':
            u=parents[v]
            capacity[u][v]-=1
            capacity[v][u]+=1
            v=u
        value+=1
