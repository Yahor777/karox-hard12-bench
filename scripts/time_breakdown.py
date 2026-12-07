"""Per-trial and per-job+arm time breakdown for every arm: where the wall time went.

python3 scripts/time_breakdown.py JOBS_DIR AUDIT_JSONL OUT_PREFIX
Writes OUT_PREFIX.csv (per-trial), OUT_PREFIX.jobs.csv (per job+arm), and OUT_PREFIX.md.
Harbor phases (env setup, agent setup, agent run, verifier) and direct tool timings
(karox6/karox6b events, opencode part timings) are per-trial. Gateway audit LLM timings
are keyed by job+arm run_id: overlapping call intervals are merged rather than summed,
residuals are never computed from shared job-level LLM time or unknown intervals, and
arm summaries count each job+arm once.
"""

import csv
import glob
import json
import os
import re
import statistics
import sys
from collections import defaultdict
from datetime import datetime

try:
    from scripts.arms import ARM
except ImportError:
    from arms import ARM


def _is_number(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def epoch(text):
    if not text or not isinstance(text, str):
        return None
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def phase_interval(result, key):
    p = result.get(key) or {}
    a, b = epoch(p.get("started_at")), epoch(p.get("finished_at"))
    if a is not None and b is not None and b >= a:
        return (a, b)
    return None


def phase(result, key):
    iv = phase_interval(result, key)
    return round(iv[1] - iv[0], 1) if iv is not None else None


def merge_intervals(intervals):
    """Return total duration covered by the union of [start, end] intervals."""
    if not intervals:
        return 0.0
    ordered = sorted((min(a, b), max(a, b)) for a, b in intervals)
    cur_s, cur_e = ordered[0]
    total = 0.0
    for s, e in ordered[1:]:
        if s <= cur_e:
            if e > cur_e:
                cur_e = e
        else:
            total += cur_e - cur_s
            cur_s, cur_e = s, e
    total += cur_e - cur_s
    return total


def call_interval(record):
    """Return (start_epoch, end_epoch) for an audit call, or None if unknown."""
    lat = record.get("latency_s")
    if not _is_number(lat) or lat < 0:
        return None
    se = record.get("start_epoch")
    if _is_number(se):
        return (float(se), float(se) + float(lat))
    ee = epoch(record.get("ts"))
    if ee is not None:
        return (float(ee) - float(lat), float(ee))
    return None


def call_end(record):
    iv = call_interval(record)
    if iv is not None:
        return iv[1]
    return epoch(record.get("ts"))


def load_audit(path):
    """Load non-preflight audit calls, indexed by run_id (and (task, arm) fallback)."""
    by_run_id = defaultdict(list)
    by_task_arm = defaultdict(list)
    if not path or not os.path.exists(path):
        return by_run_id, by_task_arm
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            rid = r.get("run_id")
            if r.get("task_id") == "preflight" or str(rid or "").startswith("preflight-"):
                continue
            raw_h = r.get("harness")
            arm = ARM.get(raw_h, raw_h) if raw_h else None
            if rid:
                by_run_id[rid].append(r)
            else:
                by_task_arm[(r.get("task_id"), arm)].append(r)
    return by_run_id, by_task_arm


def karox_tool_s(trial):
    total = 0.0
    for path in glob.glob(os.path.join(trial, "agent", "karox6.jsonl")):
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                if '"tool_finished"' in line:
                    try:
                        total += (json.loads(line).get("duration_ms") or 0) / 1000
                    except json.JSONDecodeError:
                        pass
    return round(total, 1)


def opencode_tool_s(trial):
    intervals = []
    for path in glob.glob(os.path.join(trial, "agent", "opencode.txt")):
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                if '"type":"tool_use"' not in line:
                    continue
                m = re.search(r'"time":\{"start":(\d+),"end":(\d+)', line)
                if m:
                    s, e = int(m.group(1)) / 1000, int(m.group(2)) / 1000
                    if e >= s:
                        intervals.append((s, e))
    return round(merge_intervals(intervals), 1)


def ctrf(trial):
    path = os.path.join(trial, "verifier", "ctrf.json")
    if not os.path.exists(path):
        return None, None
    try:
        with open(path, encoding="utf-8") as f:
            tests = json.load(f).get("results", {}).get("tests", [])
    except Exception:
        return None, None
    passed = sum(1 for t in tests if t.get("status") == "passed")
    return passed, len(tests)


def analyze(jobs, audit_path):
    by_run_id, by_task_arm = load_audit(audit_path)
    raw_trials = []
    for path in sorted(glob.glob(os.path.join(jobs, "*", "*", "result.json"))):
        trial_dir = os.path.dirname(path)
        job_dir = os.path.dirname(trial_dir)
        job_name = os.path.basename(job_dir)
        trial_name = os.path.basename(trial_dir)
        try:
            with open(path, encoding="utf-8") as f:
                r = json.load(f)
        except Exception:
            continue
        raw_arm = (r.get("agent_info") or {}).get("name") or ""
        arm = ARM.get(raw_arm, "other")
        task = (r.get("task_name") or "").split("/")[-1]
        agent_iv = phase_interval(r, "agent_execution")
        agent_s = round(agent_iv[1] - agent_iv[0], 1) if agent_iv is not None else None
        passed, total = ctrf(trial_dir)
        raw_trials.append({
            "job": job_name,
            "trial": trial_name,
            "trial_dir": trial_dir,
            "task": task,
            "arm": arm,
            "reward": ((r.get("verifier_result") or {}).get("rewards") or {}).get("reward"),
            "exception": (r.get("exception_info") or {}).get("exception_type") or "",
            "env_setup_s": phase(r, "environment_setup"),
            "agent_setup_s": phase(r, "agent_setup"),
            "agent_s": agent_s,
            "agent_iv": agent_iv,
            "verifier_s": phase(r, "verifier"),
            "tests_passed": passed,
            "tests_total": total,
        })

    grouped = defaultdict(list)
    for t in raw_trials:
        grouped[(t["job"], t["arm"])].append(t)

    trial_rows = []
    job_rows = []
    for (job_name, arm), group in sorted(grouped.items()):
        task = group[0]["task"]
        run_id = f"{job_name}-{arm}"
        cs = list(by_run_id.get(run_id, ())) + list(by_task_arm.get((task, arm), ()))
        ok = [c for c in cs if c.get("status") == "success"]
        failed = len(cs) - len(ok)
        r429 = sum(1 for c in cs if "RateLimit" in (c.get("error") or "") or "429" in (c.get("error") or ""))
        ttfts = [c["ttft_s"] for c in ok if _is_number(c.get("ttft_s"))]
        ttft_med = round(statistics.median(ttfts), 2) if ttfts else None
        out_tok = sum(c.get("output_tokens") or 0 for c in ok)
        reason_tok = sum(c.get("reasoning_tokens") or 0 for c in ok)

        ivs = [call_interval(c) for c in ok]
        all_intervals_known = all(iv is not None for iv in ivs)
        job_llm_wall_s = round(merge_intervals(ivs), 1) if all_intervals_known else None
        job_llm_sum_s = round(sum(c.get("latency_s") or 0 for c in ok), 1)

        agent_ivs = [t["agent_iv"] for t in group if t["agent_iv"] is not None]
        job_agent_wall_s = (
            round(merge_intervals(agent_ivs), 1)
            if agent_ivs and len(agent_ivs) == len(group)
            else None
        )
        agent_vals = [t["agent_s"] for t in group if t["agent_s"] is not None]
        job_agent_sum_s = round(sum(agent_vals), 1) if agent_vals else None

        job_agent_end = max((iv[1] for iv in agent_ivs), default=None)
        ok_ends = [call_end(c) for c in ok]
        ok_ends = [e for e in ok_ends if e is not None]
        last_ok = max(ok_ends) if ok_ends else None
        cs_with_end = [(call_end(c), c) for c in cs if call_end(c) is not None]
        last_end, last_call = max(cs_with_end, key=lambda x: x[0]) if cs_with_end else (None, None)
        ended_on_failure = bool(
            last_call is not None
            and last_call.get("status") != "success"
            and job_agent_end is not None
            and last_end is not None
            and (job_agent_end - last_end) < 120
        )
        idle_tail_s = (
            round(max(0.0, job_agent_end - last_ok), 1)
            if job_agent_end is not None and last_ok is not None
            else None
        )
        # The provider, not the agent, ended the job: stopped within 2 min of a failed
        # call, no success in its last 10 min, or failures outnumber successes.
        upstream_failed = bool(cs) and (
            ended_on_failure
            or (job_agent_end is not None and last_ok is not None and job_agent_end - last_ok > 600)
            or failed > len(ok)
        )

        shared = len(group) > 1
        llm_scope = "job_arm_shared" if shared else "trial"

        job_rows.append({
            "job": job_name,
            "task": task,
            "arm": arm,
            "run_id": run_id,
            "trials": len(group),
            "llm_scope": llm_scope,
            "agent_wall_s": job_agent_wall_s,
            "agent_sum_s": job_agent_sum_s,
            "llm_wall_s": job_llm_wall_s,
            "llm_call_sum_s": job_llm_sum_s,
            "calls": len(ok),
            "failed_calls": failed,
            "r429": r429,
            "ttft_med_s": ttft_med,
            "out_tok": out_tok,
            "reason_tok": reason_tok,
            "idle_tail_s": idle_tail_s,
            "upstream_failed": upstream_failed,
        })

        for t in group:
            agent_s = t["agent_s"]
            trial_llm_s = None if shared else job_llm_wall_s
            if arm in ("karox6", "karox6b"):
                tool_s = karox_tool_s(t["trial_dir"])
                if not shared and trial_llm_s is not None and agent_s is not None:
                    rem = round(agent_s - trial_llm_s - tool_s, 1)
                    other_s = rem if rem >= 0 else None
                else:
                    other_s = None
            elif arm == "opencode_v2":
                tool_s = opencode_tool_s(t["trial_dir"])
                if not shared and trial_llm_s is not None and agent_s is not None:
                    rem = round(agent_s - trial_llm_s - tool_s, 1)
                    other_s = rem if rem >= 0 else None
                else:
                    other_s = None
            else:
                if not shared and trial_llm_s is not None and agent_s is not None:
                    rem = round(agent_s - trial_llm_s, 1)
                    tool_s = rem if rem >= 0 else None
                else:
                    tool_s = None
                other_s = None

            trial_rows.append({
                "job": job_name,
                "trial": t["trial"],
                "task": t["task"],
                "arm": arm,
                "reward": t["reward"],
                "exception": t["exception"],
                "env_setup_s": t["env_setup_s"],
                "agent_setup_s": t["agent_setup_s"],
                "agent_s": agent_s,
                "verifier_s": t["verifier_s"],
                "llm_scope": llm_scope,
                "llm_s": trial_llm_s,
                "job_llm_wall_s": job_llm_wall_s,
                "job_llm_sum_s": job_llm_sum_s,
                "tool_s": tool_s,
                "other_s": other_s,
                "job_calls": len(ok),
                "job_failed_calls": failed,
                "job_r429": r429,
                "job_ttft_med_s": ttft_med,
                "job_out_tok": out_tok,
                "job_reason_tok": reason_tok,
                "idle_tail_s": idle_tail_s,
                "upstream_failed": upstream_failed,
                "tests_passed": t["tests_passed"],
                "tests_total": t["tests_total"],
            })

    return trial_rows, job_rows


def main():
    jobs, audit_path, prefix = sys.argv[1:4]
    trial_rows, job_rows = analyze(jobs, audit_path)
    if not trial_rows:
        print("no trials")
        return

    with open(prefix + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(trial_rows[0]))
        w.writeheader()
        w.writerows(trial_rows)

    with open(prefix + ".jobs.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(job_rows[0]))
        w.writeheader()
        w.writerows(job_rows)

    trial_cols = ["job", "task", "arm", "reward", "agent_s", "llm_s", "llm_scope",
                  "tool_s", "other_s", "tests_passed", "tests_total"]
    job_cols = ["job", "task", "arm", "trials", "agent_wall_s", "agent_sum_s",
                "llm_wall_s", "llm_call_sum_s", "calls", "failed_calls", "r429",
                "ttft_med_s", "out_tok", "upstream_failed"]

    with open(prefix + ".md", "w", encoding="utf-8") as f:
        f.write("## Time breakdown per trial\n\n")
        f.write("LLM time is only shown per trial when a single trial owns the job+arm `run_id` "
                "and call intervals are known; shared job+arm LLM metrics appear in the job+arm table below.\n\n")
        f.write("| " + " | ".join(trial_cols) + " |\n|" + "---|" * len(trial_cols) + "\n")
        for row in sorted(trial_rows, key=lambda x: (x["task"], x["arm"], x["job"], x["trial"])):
            f.write("| " + " | ".join("" if row[c] is None else str(row[c]) for c in trial_cols) + " |\n")

        f.write("\n## LLM time breakdown per job+arm\n\n")
        f.write("| " + " | ".join(job_cols) + " |\n|" + "---|" * len(job_cols) + "\n")
        for row in sorted(job_rows, key=lambda x: (x["task"], x["arm"], x["job"])):
            f.write("| " + " | ".join("" if row[c] is None else str(row[c]) for c in job_cols) + " |\n")

        f.write("\n## Summary by arm\n\n")
        f.write("| arm | trials | solved | agent_s sum | llm_wall_s sum | llm_call_sum_s | tool_s sum | "
                "calls | failed_calls | r429 | upstream_failed_jobs |\n"
                "|---|---|---|---|---|---|---|---|---|---|---|\n")
        for arm in sorted({x["arm"] for x in trial_rows}):
            rs = [x for x in trial_rows if x["arm"] == arm]
            js = [x for x in job_rows if x["arm"] == arm]
            llm_wall_vals = [x["llm_wall_s"] for x in js if x["llm_wall_s"] is not None]
            llm_wall_cell = str(round(sum(llm_wall_vals))) if len(llm_wall_vals) == len(js) else ""
            f.write(
                f"| {arm} | {len(rs)} | {sum(1 for x in rs if x['reward'] == 1)} | "
                f"{round(sum(x['agent_s'] or 0 for x in rs))} | "
                f"{llm_wall_cell} | "
                f"{round(sum(x['llm_call_sum_s'] or 0 for x in js))} | "
                f"{round(sum(x['tool_s'] or 0 for x in rs))} | "
                f"{sum(x['calls'] for x in js)} | "
                f"{sum(x['failed_calls'] for x in js)} | "
                f"{sum(x['r429'] for x in js)} | "
                f"{sum(1 for x in js if x['upstream_failed'])} |\n"
            )
    print(len(trial_rows), "trials ->", prefix + ".csv/.jobs.csv/.md")


if __name__ == "__main__":
    main()
