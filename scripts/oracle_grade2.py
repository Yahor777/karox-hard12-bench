"""Acceptance-oracle v2, step 0 (model-less): run the oracle's own test files with the
harness runner (pytest + scripts/oracle_probe.py, no oracle-written run.sh) at HEAD (twice,
for flakiness) and on every archived final diff of the task (re-run once when a test fails).

    python3 scripts/oracle_grade2.py <task dir name> <oracle artifacts dir> <bundle.jsonl> <out dir>
Writes <out dir>/<task>.jsonl: HEAD row, then one row per archived trial, with per-test
probe records (outcome, exc, line, raised_in_test, executed, stmts). Hidden tests are never run.
"""
import glob
import json
import pathlib
import re
import shlex
import subprocess
import sys

task, art, bundle, out = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3], pathlib.Path(sys.argv[4])
out.mkdir(parents=True, exist_ok=True)
NAME = "oracleg2"
PROBE = pathlib.Path(__file__).with_name("oracle_probe.py")
BEGIN, END = "@@ORACLE_PROBE_BEGIN@@", "@@ORACLE_PROBE_END@@"


def sh(cmd, timeout=1800, stdin=None):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, input=stdin,
                              encoding="utf-8", errors="replace")
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 124, "", "timeout")


def is_oracle_path(path):
    return path.startswith(".karox_oracle/") or pathlib.PurePosixPath(path).name.startswith("test_karox_oracle")


def split_diff(text):
    parts = re.split(r"(?m)^(?=diff --git )", text)
    return [(re.match(r"diff --git a/(\S+) b/", p).group(1), p) for p in parts if p.startswith("diff --git ")]


def write(rows):
    with open(out / f"{task}.jsonl", "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row) + "\n")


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
test_files = [p for p, _ in chunks if pathlib.PurePosixPath(p).name.startswith("test_karox_oracle") and p.endswith(".py")]
if not test_files:
    write([{"task": task, "case": "HEAD", "note": "no oracle test file", "oracle_files": [p for p, _ in chunks]}])
    sys.exit(0)

image = "oracle-" + task.lower()
built = sh(["docker", "build", "-q", "-t", image, f"hard12_tasks/{task}/environment"], timeout=2400)
if built.returncode:
    write([{"task": task, "case": "HEAD", "note": "build failed: " + built.stderr[-300:]}])
    sys.exit(0)


def apply(patch, atomic=False):
    sh(["docker", "exec", "-i", NAME, "bash", "-c", "cat > /tmp/p.diff"], stdin=patch)
    ok = sh(["docker", "exec", NAME, "bash", "-c", "cd /testbed && git apply --whitespace=nowarn /tmp/p.diff"])
    if ok.returncode == 0 or atomic:
        return ok.returncode == 0
    ok = sh(["docker", "exec", NAME, "bash", "-c", "cd /testbed && patch --batch -f -p1 -i /tmp/p.diff"])
    return ok.returncode == 0


def pytest_once(no_addopts):
    files = " ".join(shlex.quote(p) for p in test_files)
    extra = '-o addopts="" -p no:xdist' if no_addopts else ""
    cmd = ("cd /testbed; source /opt/conda/bin/activate testbed 2>/dev/null; rm -f /tmp/probe.json; unset PYTEST_ADDOPTS; "
           f"PYTHONPATH=/oprobe${{PYTHONPATH:+:$PYTHONPATH}} ORACLE_PROBE_OUT=/tmp/probe.json "
           f"timeout 600 python -m pytest -rA -p no:cacheprovider -p oracle_probe {extra} {files} > /tmp/pytest.log 2>&1; "
           f"echo EXIT=$?; echo {BEGIN}; cat /tmp/probe.json 2>/dev/null; echo; echo {END}; tail -c 1500 /tmp/pytest.log")
    res = sh(["docker", "exec", NAME, "bash", "-c", cmd], timeout=700)
    probe = {}
    if BEGIN in res.stdout:
        body = res.stdout.split(BEGIN, 1)[1].split(END, 1)[0].strip()
        try:
            probe = json.loads(body) if body else {}
        except ValueError:
            probe = {}
    tail = res.stdout.split(END, 1)[1] if END in res.stdout else res.stdout[-1500:]
    return probe, tail


def run_suite():
    probe, tail = pytest_once(True)
    mode = "no_addopts"
    if not any(v.get("outcome") in ("passed", "failed") for v in probe.values()):
        probe2, tail2 = pytest_once(False)
        if any(v.get("outcome") in ("passed", "failed") for v in probe2.values()):
            probe, tail, mode = probe2, tail2, "addopts"
    return probe, tail, mode


def run_case(agent_diff, repeat):
    sh(["docker", "rm", "-f", NAME])
    sh(["docker", "run", "-d", "--name", NAME, "--entrypoint", "sleep", image, "infinity"])
    sh(["docker", "exec", NAME, "git", "config", "--global", "--add", "safe.directory", "/testbed"])
    sh(["docker", "exec", NAME, "mkdir", "-p", "/oprobe"])
    sh(["docker", "cp", str(PROBE), f"{NAME}:/oprobe/oracle_probe.py"])
    applied = None
    if agent_diff is not None:
        keep = "".join(c for p, c in split_diff(agent_diff) if not is_oracle_path(p))
        applied = apply(keep) if keep.strip() else True
    oracle_ok = apply(oracle_patch, atomic=True)
    probe, tail, mode = run_suite()
    row = {"applied": applied, "oracle_applied": oracle_ok, "mode": mode, "probe": probe,
           "tail": "" if probe else tail}
    if repeat == "always" or (repeat == "on_fail" and any(v.get("outcome") != "passed" for v in probe.values())):
        row["probe2"], _, _ = run_suite()
    sh(["docker", "rm", "-f", NAME])
    return row


rows = [{"task": task, "case": "HEAD", "test_files": test_files, **run_case(None, "always")}]
write(rows)
for line in open(bundle, encoding="utf-8"):
    t = json.loads(line)
    if t["task"] != task:
        continue
    rows.append({"task": task, "case": t["trial"], "arm": t["arm"], "run": t["run"], "reward": t["reward"],
                 "void": t["void"], **run_case(t["diff"], "on_fail")})
    write(rows)
print(json.dumps({"task": task, "cases": len(rows),
                  "head": {k.split("::")[-1]: v.get("outcome") for k, v in rows[0]["probe"].items()}}))
