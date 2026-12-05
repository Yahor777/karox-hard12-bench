"""Per-run report for any taskset: solves from Harbor's own verifier reward, tokens and
list-price cost from the gateway audit, and a PROBLEMS table that says what went wrong.

    python3 run_report.py <merged jobs dir> <merged audit.jsonl> <out prefix> [upstream]

Writes <out>.json and <out>.md. The solve is the trial's verifier reward (the task's own
tests), so it needs no per-taskset metadata. Gateway calls of the preflight probe
(task_id "preflight") are left out of tokens and cost.
"""
import collections
import datetime as dt
import json
import re
import sys
from pathlib import Path

ARM = {"karo": "karox5", "karox6-hard12": "karox6", "karox6b-hard12": "karox6b",
       "opencode-v2-hard12": "opencode_v2", "deepseek-harness-hard12": "deepseek_harness",
       "codex-hard12": "codex", "claude-code-hard12": "claude_code"}
# USD per 1M tokens (input, cached input, output): list prices of the model each lane serves.
GLM = (0.15, 0.03, 0.50)
PRICE = {"freeinference": GLM, "dahl": GLM, "dahl2": GLM, "orglm": GLM,
         "anthropic": (1.0, 0.10, 5.0), "tokenharbor": (1.0, 0.10, 5.0),
         "stealth": (0.0, 0.0, 0.0)}
JOB_RE = re.compile(r"^hard12-(?P<tag>[a-z0-9]+)-(?P<n>\d\d)b?-(?P<task>.+)$")


def ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def main():
    jobs, audit, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    price = PRICE.get(sys.argv[4] if len(sys.argv) > 4 else "")
    calls = collections.defaultdict(collections.Counter)  # (run_id) -> counters
    errors = collections.defaultdict(collections.Counter)  # arm -> error kind -> n
    for line in audit.read_text(errors="replace").splitlines() if audit.is_file() else []:
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("task_id") == "preflight":
            continue
        c = calls[r.get("run_id") or "?"]
        c["calls"] += 1
        if r.get("status") == "success":
            c["ok"] += 1
            c["in"] += r.get("input_tokens") or 0
            c["cached"] += r.get("cached_input_tokens") or 0
            c["out"] += r.get("output_tokens") or 0
        else:
            err = r.get("error") or "?"
            c["r429"] += "RateLimit" in err or "429" in err
            kind = re.sub(r"\d+", "N", err.split(" - ")[-1])[:90]
            errors[r.get("harness") or "?"][kind] += 1

    rows = []
    for res in sorted(jobs.glob("hard12-*/*/result.json")):
        m = JOB_RE.match(res.parent.parent.name)
        if not m:
            continue
        d = json.loads(res.read_text())
        arm = ARM.get((d.get("agent_info") or {}).get("name"), (d.get("agent_info") or {}).get("name"))
        ex = d.get("agent_execution") or {}
        try:
            wall = (ts(ex["finished_at"]) - ts(ex["started_at"])).total_seconds()
        except (KeyError, TypeError, ValueError):
            wall = None
        reward = ((d.get("verifier_result") or {}).get("rewards") or {}).get("reward")
        exc = (d.get("exception_info") or {}).get("exception_type")
        c = calls.get(f"{res.parent.parent.name}-{arm}", collections.Counter())
        cost = None
        if price:
            cost = ((c["in"] - c["cached"]) * price[0] + c["cached"] * price[1] + c["out"] * price[2]) / 1e6
        rows.append({"n": int(m["n"]), "task": m["task"], "tag": m["tag"], "arm": arm, "trial": res.parent.name,
                     "reward": reward, "solved": reward == 1.0, "exception": exc, "wall_s": wall,
                     "calls": c["calls"], "calls_ok": c["ok"], "r429": c["r429"], "tok_in": c["in"],
                     "tok_cached": c["cached"], "tok_out": c["out"], "cost_usd": cost})
    (out.with_suffix(".json")).write_text(json.dumps(rows, indent=1) + "\n")

    arms = sorted({r["arm"] for r in rows}, key=lambda a: (not a.startswith("karox"), a))
    md = ["# Run report", "", "Solved = Harbor verifier reward 1 (the task's own tests). "
          "Cost = list price of the lane's model" + ("" if price else " (unknown for this lane)") + ".", "",
          "| arm | trials | solved | wall min | calls | failed calls | 429 | input M | cached % | output k | cost $ | $ / trial |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in arms:
        rs = [r for r in rows if r["arm"] == a]
        tin, tca = sum(r["tok_in"] for r in rs), sum(r["tok_cached"] for r in rs)
        cost = sum(r["cost_usd"] or 0 for r in rs) if price else None
        md.append(f"| {a} | {len(rs)} | {sum(r['solved'] for r in rs)} | {sum(r['wall_s'] or 0 for r in rs) / 60:.0f} | "
                  f"{sum(r['calls'] for r in rs)} | {sum(r['calls'] - r['calls_ok'] for r in rs)} | "
                  f"{sum(r['r429'] for r in rs)} | {tin / 1e6:.1f} | {100 * tca / max(tin, 1):.0f} | "
                  f"{sum(r['tok_out'] for r in rs) / 1e3:.0f} | "
                  + (f"{cost:.2f} | {cost / len(rs):.3f} |" if cost is not None else "n/a | n/a |"))
    md += ["", "| # | task | " + " | ".join(arms) + " |", "|---|---|" + "---|" * len(arms)]
    for n, task in sorted({(r["n"], r["task"]) for r in rows}):
        cells = []
        for a in arms:
            rs = [r for r in rows if r["n"] == n and r["arm"] == a]
            cells.append(" ".join(("✓" if r["solved"] else "✗" if r["reward"] is not None else "?")
                                  + f"{(r['wall_s'] or 0) / 60:.0f}m" for r in rs) or "—")
        md.append(f"| {n} | {task} | " + " | ".join(cells) + " |")

    problems = []
    for r in rows:
        where = f"{r['n']} {r['task']} {r['arm']}"
        if r["reward"] is None:
            problems.append(f"no verifier reward: {where} (exception {r['exception']})")
        elif r["exception"]:
            problems.append(f"trial exception {r['exception']}: {where}")
        if r["calls_ok"] == 0:
            problems.append(f"no successful model call: {where}")
        elif r["calls"] and (r["calls"] - r["calls_ok"]) / r["calls"] > 0.25:
            problems.append(f"{r['calls'] - r['calls_ok']}/{r['calls']} model calls failed: {where}")
    for a, kinds in errors.items():
        for kind, k in kinds.most_common(3):
            problems.append(f"gateway error x{k} ({a}): {kind}")
    md += ["", "## Problems", ""] + ([f"- {p}" for p in problems] or ["- none"])
    (out.with_suffix(".md")).write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
