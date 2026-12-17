"""Optional floating search. The exact certificate and its proof do not depend on this solver."""
import sys

import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix

from rows import audit, read


def fit(A, rhs):
    inv = 1/np.sqrt(np.maximum(1, np.asarray(A.multiply(A).sum(axis=1)).ravel()))
    U = A.multiply(inv[:, None]).tocsr()
    V = U.T.tocsr()

    def penalty(y):
        s = np.maximum(rhs-V@y, 0)
        return 0.5*(s@s), -(U@s)

    r = minimize(penalty, np.zeros(len(inv)), method="L-BFGS-B", jac=True,
                 options=dict(maxiter=360, ftol=1e-22, gtol=1e-14, maxcor=7))
    return np.rint(100000*inv*r.x).astype(np.int64)


n, t, keys, triples = read(sys.stdin)
i, j, v = zip(*triples)
A = coo_matrix((v, (i, j)), shape=(len(keys),len(n))).tocsc()
A = A.multiply(1/np.array(n)).tocsr()
density = np.array(t)/(49*np.array(n))
low = fit(A, .318-density)
high = fit(A, density-.331)
table = {k:(int(a), int(b)) for k, a, b in zip(keys, low, high) if a or b}
audit(n, t, keys, triples, table)
with open("candidate.txt", "x") as f:
    for (x,y),(l,h) in sorted(table.items()):
        print(x,y,l,h,file=f)
