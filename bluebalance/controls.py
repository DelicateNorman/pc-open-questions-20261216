"""Untrusted-certificate checks; all comparisons are exact."""

from pathlib import Path
from verify import certify, only
from cover import build
import json


def reject(data):
    try:
        certify(data, quiet=True)
    except ValueError:
        return 1
    raise AssertionError(data)


if __name__ == "__main__":
    data = json.loads(
        Path(__file__).with_name("boxes.json").read_text(), object_pairs_hook=only
    )
    assert build() == data
    leaves = data["leaves"]
    count = 0
    for i in range(len(leaves)):
        count += reject(data | {"leaves": leaves[:i] + leaves[i + 1 :]})
        count += reject(data | {"leaves": leaves + [leaves[i]]})
    for changes in (
        {"depth": True},
        {"depth": 31},
        {"depth": 4},
        {"leaves": []},
        {"leaves": [[540, 618, 3, 0]]},
        {"leaves": [[540, 618, 3, 3]]},
        {"leaves": [[540, 618, 2, 0]]},
        {"leaves": [[540, 618, True, 0]]},
        {"leaves": [[540, 618, 3, 0, 0]]},
        {"target": 620},
    ):
        count += reject(data | changes)
    print("cover reproduced;", count, "invalid or insufficient certificates rejected")
