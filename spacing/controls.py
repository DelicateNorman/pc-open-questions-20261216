"""Refuse both overspending and undercoverage, not just malformed inputs."""
from verify import data, compile_checker, tables, P, U, Path, TemporaryDirectory
import subprocess

path=Path(__file__).with_name("rings.txt")
head,*rows=path.read_text().splitlines()
d,r,l=map(int,head.split())
with TemporaryDirectory() as tmp:
    exe=compile_checker(tmp)
    p=Path(tmp)/"case.txt"
    malformed=[
        "",head,head+" 0\n"+rows[0],
        *[head+"\n"+line for line in ["-1 0 1","1 -1 1","0 0 -1","0 0 0","1.0 2 3",
              "0 0","1 2 3 4",f"0 0 {P+1}",f"{4*U+1} 0 1",f"0 {4*U+1} 1"]],
        *[f"{x} {y} {z}\n{rows[0]}" for x,y,z in [
            (8501,r,l),(d,25001,l),(d,r,0),(d,r,P//6),(d,r,-1)]],
        "\n".join([head]+rows[:1]*257),
        # Legal coordinate and weight fields, total cost too high.
        "\n".join([head]+rows+rows),
        "\n".join([head]+[f"{U} {U} {P}"]*2)]
    for case in malformed:
        p.write_text(case+"\n")
        try:
            data(p)
        except ValueError:
            continue
        raise RuntimeError("invalid budget accepted")
    print(len(malformed),"bad inputs or excessive budgets rejected",flush=True)
    for case in [rows[:3],rows[::2]]:
        p.write_text("\n".join([head]+case)+"\n")
        values=data(p)
        proc=subprocess.run([str(exe)],text=True,input="\n".join(tables(*values))+"\n",
                            stdout=subprocess.PIPE)
        if proc.returncode!=1 or "unresolved" not in proc.stdout:
            raise RuntimeError("missing rejection for deleted rings")
        print("correctly rejected:",proc.stdout.splitlines()[-1])
