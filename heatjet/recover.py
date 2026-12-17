"""A second exact computation. Compile grid.cpp first and pass the executable path."""

import json
from pathlib import Path
import subprocess
import sys
from math import isqrt
from fractions import Fraction
from verify import read, jet_sums


def primes():
    p = 2**30 + 1
    while p > 2**29:
        p -= 512
        if any(p % k == 0 for k in range(3, isqrt(p) + 1, 2)):
            continue
        for a in range(2, p):
            z = pow(a, (p - 1) // 512, p)
            if pow(z, 256, p) == p - 1:
                yield p, z
                break


def key(a, b):
    return tuple(sorted((abs(a), abs(b), abs(a - b))))


def check(case, exe):
    table = {key(m, n): c for m, n, c in case["coefficients"]}
    a = {(0, 0): case["scale"]}
    for m in range(-32, 33):
        for n in range(-32, 33):
            if key(m, n) in table:
                a[m, n] = table[key(m, n)]
    assert a == read(case)[0]
    h = sum(map(abs, a.values()))
    K = max(max(abs(i), abs(j)) for i, j in a)
    bound = 2**20 * h**6 * (3 * K) ** 6
    inputs = []
    moduli = []
    total = 1
    for p, z in primes():
        moduli.append(p)
        lines = [f"{p} {z} {len(a)}"] + [f"{m} {n} {c}" for (m, n), c in a.items()]
        inputs.append("\n".join(lines))
        total *= p
        if total > 2 * bound * p:
            break
    output = subprocess.check_output(
        [str(Path(exe).resolve())], input="\n".join(inputs), text=True
    )
    values = [0, 0, 0]
    modulus = 1
    for p, line in zip(moduli, output.splitlines(), strict=True):
        if line == "skip":
            continue
        for i, b in enumerate(map(int, line.split())):
            values[i] += modulus * ((b - values[i]) * pow(modulus, -1, p) % p)
        modulus *= p
    assert modulus > 2 * bound
    result = tuple((v + modulus // 2) % modulus - modulus // 2 for v in values)
    assert max(map(abs, result)) <= bound
    assert result == jet_sums(a)
    I, Q, D = result
    assert Fraction(I * D, Q * Q) < Fraction(*case["upper"])
    print(
        "Matched all three integrals with",
        modulus.bit_length(),
        "CRT bits;",
        "magnitude bound",
        bound.bit_length(),
        "bits",
    )


if __name__ == "__main__":
    check(json.loads(Path(__file__).with_name("witness.json").read_text()), sys.argv[1])
