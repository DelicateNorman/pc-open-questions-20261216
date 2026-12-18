"""Check a sufficient counterexample, or demonstrate why the sample modes fail."""

from pathlib import Path
from fractions import Fraction
import sys
import json
import modes
import verify


def compatible(bracket, disk):
    d = Fraction(bracket[0])
    assert 0 < d < Fraction(1, 2) and Fraction(disk[0]) == d
    assert 0 < Fraction(disk[2]) <= Fraction(bracket[6])
    assert disk[-1] in ("growing-real", "growing-pair")


def check(bracket, disk):
    compatible(bracket, disk)
    print("stationary exclusion coefficients", verify.check(bracket))
    print("temporal linear / error", modes.check(disk).str(9))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        pair = json.loads(Path(sys.argv[1]).read_text())
        assert type(pair) is list and len(pair) == 2
        check(*pair)
        print("certified preemption")
    else:
        assert len(sys.argv) == 1
        root = Path(__file__).parent
        brackets = json.loads((root / "bounds.json").read_text())
        disks = json.loads((root / "disks.json").read_text())
        rejected = 0
        for bracket in brackets:
            for disk in disks:
                try:
                    compatible(bracket, disk)
                except AssertionError:
                    rejected += 1
        assert rejected == 9
        print(
            "no supplied pair meets the counterexample conditions:",
            rejected,
            "excluded before spectral checks",
        )
