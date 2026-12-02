"""Acceptance-oracle audit, stage A: one task variant per night id, whose instruction asks
KaroX to write a blind acceptance suite (data/oracle_prompt.md + the original task text)
instead of the change. Its grader only keeps the diff (the suite) and writes reward 0.

    python3 scripts/make_oracle_tasks.py <set name> <night id> [<night id> ...]
Writes oracle_tasks/<task dir name>/ and data/sets/<set name>.txt.
"""
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROMPT = (ROOT / "data" / "oracle_prompt.md").read_text(encoding="utf-8")
GRADER = """#!/bin/bash
# Acceptance-oracle audit: keep the suite the agent wrote; nothing is graded here.
cd /testbed
git config --global --add safe.directory /testbed
mkdir -p /logs/verifier
(git add -A -N . && git diff HEAD) > /logs/verifier/agent.diff 2>/dev/null; git reset -q 2>/dev/null
echo 0 > /logs/verifier/reward.txt
exit 0
"""
set_name, ids = sys.argv[1], [int(x) for x in sys.argv[2:]]
night = [line.split() for line in open(ROOT / "data" / "night_tasks.txt", encoding="utf-8")]
out_lines = []
for n in ids:
    src = ROOT / "hard12_tasks" / ("h12-" + night[n - 1][1][:40])
    dst = ROOT / "oracle_tasks" / src.name
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("solution"))
    shutil.rmtree(dst / "tests")
    (dst / "tests").mkdir()
    (dst / "tests" / "test.sh").write_text(GRADER, encoding="utf-8", newline="\n")
    task_text = (src / "instruction.md").read_text(encoding="utf-8")
    (dst / "instruction.md").write_text(PROMPT + task_text, encoding="utf-8", newline="\n")
    toml = (dst / "task.toml").read_text(encoding="utf-8")
    # the suite needs far less time than the change; keep the agent budget short
    toml = re.sub(r"(^\[agent\]\n(?:(?!^\[).*\n)*?timeout_sec\s*=\s*)[\d.]+", r"\g<1>1500.0", toml, flags=re.M)
    (dst / "task.toml").write_text(toml, encoding="utf-8", newline="\n")
    out_lines.append(f"oracle_tasks/{src.name}")
(ROOT / "data" / "sets" / f"{set_name}.txt").write_text("\n".join(out_lines) + "\n", encoding="utf-8", newline="\n")
print(f"{len(out_lines)} oracle tasks -> data/sets/{set_name}.txt")
