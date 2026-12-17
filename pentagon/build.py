"""Build a rational Gram witness in chord order, with five identical frame metrics."""
from fractions import Fraction as F
import json

A = F(53031, 100000)
B = F(309, 4000)
R = (2*B-1)*(A*A+A-1)/(2*(A-B))
Q = (1-2*A)*(B*B+B-1)/(2*(A-B))


def record():
    assert R > 0 and Q > 0
    D = [[1, 0, 0], [0, R, 0], [0, 0, R*Q]]
    X = [[A, R, 0], [-R, -R/2, R*Q], [0, -R*Q, B*R*Q]]

    def mat(rows):
        return [[str(t) for t in row] for row in rows]

    return {"metrics": [mat(D) for _ in range(5)],
            "edges": [mat(X) for _ in range(5)],
            "test": ["1", "0", "0"]*5,
            "score_squared": ["0.056767112"]*5,
            "claim": "1.06787183"}


if __name__ == "__main__":
    print(json.dumps(record(), separators=(",", ":")))
