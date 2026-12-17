"""Numerical discovery only. The exact verifier does not assume stationarity."""

import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 90
cap = mp.mpf("0.95")


def probability(a, b, p, x):
    return (
        (p * a) ** 2
        + (1 - p) ** 2
        + (4 * b**2 + 2 * a) * p * (1 - p)
        + 4 * b * (1 - p - p * a) * x
        - 4 * a * x**2
    ) / (1 + a**2 + 2 * b**2)


def vertex(a, b):
    return b * (1 - cap - cap * a) / (2 * a)


def objective(a, b):
    return probability(a, b, cap, vertex(a, b))


def constraint(a, b):
    return probability(a, b, mp.mpf("0.5"), mp.mpf("0.45")) - mp.mpf("0.5")


def da(f, a, b):
    return mp.diff(f, (a, b), (1, 0))


def db(f, a, b):
    return mp.diff(f, (a, b), (0, 1))


def stationary(a, b):
    return da(objective, a, b) * db(constraint, a, b) - db(objective, a, b) * da(
        constraint, a, b
    )


a, b = mp.findroot((constraint, stationary), (0.02745, 0.29555))
t = da(objective, a, b) / da(constraint, a, b)
k = 10**42
data = dict(
    places=42,
    a=int(k * a),
    b=int(k * b) + 1,  # round up to retain power
    x=int(k * vertex(a, b)),
    t=int(k * t),
    digits=38,
    floor=int(objective(a, b) * 10**38),
)
assert data == json.loads(Path(__file__).with_name("witness.json").read_bytes())
print("recovered all fields; numerical estimate:", mp.nstr(objective(a, b), 45))
