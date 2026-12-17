"""Negative tests: run with the compiled verify.cpp executable as argument."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

rows = Path(__file__).with_name("cuts.txt").read_text().splitlines()
cases = ["1 2 3", "x 1 2 3", "-1 0 1 0", "1 1 2 3", "1 2 3 4 5",
         "4194304 0 1 0", "0 0 -30001 1", "0 0 1 30001",
         rows[0] + "\n" + rows[0]]
data = [list(map(int, s.split())) for s in rows]
cases.append("")
for a, b in [(-1, 1), (1, -1), (0, 1), (1, 0)]:
    cases.append("\n".join(f"{x} {y} {a*l} {b*h}" for x, y, l, h in data))
with TemporaryDirectory() as tmp:
    f = Path(tmp)/"trial.txt"
    for i, s in enumerate(cases):
        f.write_text(s)
        r = subprocess.run([str(Path(sys.argv[1]).resolve()), str(f)], capture_output=True)
        assert r.returncode == 1 and (b"not certified" in r.stderr) == (i >= 9), (i,r)
print("9 malformed records and 5 invalid dual tables rejected")
