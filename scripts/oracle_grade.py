"""Acceptance-oracle audit, stage B (model-less): run the blind suite a KaroX oracle
session wrote (stage A, make_oracle_tasks.py) on the repository at HEAD and on every
archived final diff of the same task, so its verdicts can be compared with the hidden tests.

    python3 scripts/oracle_grade.py <task dir name> <oracle artifacts dir> <bundle.jsonl> <out dir>
Writes <out dir>/<task>.jsonl: one row for HEAD, then one per archived trial, with the
per-test status of the oracle suite. The hidden tests are never run or read here.
"""
import glob
import json
import pathlib
import re
import subprocess
import sys

task, art, bundle, out = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3], pathlib.Path(sys.argv[4])
out.mkdir(parents=True, exist_ok=True)
NAME = "oracleg"
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
RESULT = re.compile(r"^(PASSED|FAILED|ERROR|XFAIL|XPASS|SKIPPED)\s+(\S+)(?:\s+-\s+(.*))?$")


def sh(cmd, timeout=1800, stdin=None):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, input=stdin,
                              encoding="utf-8", errors="replace")
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 124, "", "timeout")


def is_oracle_path(path: str) -> bool:
    return path.startswith(".karox_oracle/") or pathlib.PurePosixPath(path).name.startswith("test_karox_oracle")


def split_diff(text: str):
    """[(path, chunk)] for a git diff."""
    parts = re.split(r"(?m)^(?=diff --git )", text)
    return [(re.match(r"diff --git a/(\S+) b/", p).group(1), p) for p in parts if p.startswith("diff --git ")]


def write(rows):
    with open(out / f"{task}.jsonl", "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row) + "\n")


rows = []
oracle_diff = None
for f in glob.glob(str(art / "**/jobs/*/*__*/result.json"), recursive=True):
    r = json.load(open(f, encoding="utf-8"))
    if (r.get("task_name") or "").split("/")[-1][:44] == task:  # dirs: "h12-" + slug[:40]
        d = pathlib.Path(f).parent / "verifier" / "agent.diff"
        oracle_diff = d.read_text(encoding="utf-8", errors="replace") if d.is_file() else ""
        break
if oracle_diff is None:
    write([{"task": task, "case": "HEAD", "note": "no oracle trial"}])
    sys.exit(0)
chunks = split_diff(oracle_diff)
oracle_patch = "".join(c for p, c in chunks if is_oracle_path(p))
stray = [p for p, _ in chunks if not is_oracle_path(p)]
if ".karox_oracle/run.sh" not in [p for p, _ in chunks]:
    write([{"task": task, "case": "HEAD", "note": "no run.sh", "oracle_files": [p for p, _ in chunks]}])
    sys.exit(0)

image = "oracle-" + task.lower()
built = sh(["docker", "build", "-q", "-t", image, f"hard12_tasks/{task}/environment"], timeout=2400)
if built.returncode:
    write([{"task": task, "case": "HEAD", "note": "build failed: " + built.stderr[-300:]}])
    sys.exit(0)


def apply(patch: str) -> bool:
    sh(["docker", "exec", "-i", NAME, "bash", "-c", "cat > /tmp/p.diff"], stdin=patch)
    ok = sh(["docker", "exec", NAME, "bash", "-c", "cd /testbed && git apply --whitespace=nowarn /tmp/p.diff"])
    if ok.returncode == 0:
        return True
    ok = sh(["docker", "exec", NAME, "bash", "-c", "cd /testbed && patch --batch -f -p1 -i /tmp/p.diff"])
    return ok.returncode == 0


def run_case(agent_diff):
    sh(["docker", "rm", "-f", NAME])
    sh(["docker", "run", "-d", "--name", NAME, "--entrypoint", "sleep", image, "infinity"])
    sh(["docker", "exec", NAME, "git", "config", "--global", "--add", "safe.directory", "/testbed"])
    applied = None
    if agent_diff is not None:
        keep = "".join(c for p, c in split_diff(agent_diff) if not is_oracle_path(p))
        applied = apply(keep) if keep.strip() else True
    oracle_ok = apply(oracle_patch)
    res = sh(["docker", "exec", NAME, "bash", "-c",
              "cd /testbed; source /opt/conda/bin/activate testbed 2>/dev/null; "
              "timeout 600 bash .karox_oracle/run.sh 2>&1"], timeout=700)
    sh(["docker", "rm", "-f", NAME])
    status, msgs = {}, {}
    for line in ANSI.sub("", res.stdout).splitlines():
        m = RESULT.match(line.strip())
        if m and "::" in m.group(2):
            status[m.group(2)] = m.group(1)
            if m.group(3):
                msgs[m.group(2)] = m.group(3)[:300]
    return {"applied": applied, "oracle_applied": oracle_ok, "exit": res.returncode, "status": status,
            "msgs": msgs, "tail": "" if status else res.stdout[-1500:]}


rows.append({"task": task, "case": "HEAD", "stray_files": stray, **run_case(None)})
write(rows)
for line in open(bundle, encoding="utf-8"):
    t = json.loads(line)
    if t["task"] != task:
        continue
    rows.append({"task": task, "case": t["trial"], "arm": t["arm"], "run": t["run"], "reward": t["reward"],
                 "void": t["void"], **run_case(t["diff"])})
    write(rows)
print(json.dumps({"task": task, "cases": len(rows), "head": rows[0].get("status")}))
