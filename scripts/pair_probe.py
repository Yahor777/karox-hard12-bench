"""Pairwise patch-selection probe (KaroX-6/bench/prereg_pair1.md): a same-model judge sees the task
statement and two final diffs and names the one more likely to pass hidden tests.

python3 scripts/pair_probe.py CASES_DIR OUT_DIR SAMPLES
CASES_DIR/<case>/{instruction.md,p.diff,q.diff}; sample k shows p as A when k is even, else as B.
Which diff passes is not in this repo. Key only from ANTHROPIC_API_KEY; never printed. A request that
was sent and failed is not retried (it may have been billed); only 429/529 refusals are retried.
"""

import concurrent.futures
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

URL = "https://api.anthropic.com/v1/messages"
MODEL = "claude-haiku-5-5"
MAX_DIFF_CHARS = 60_000
STATS = {"refused": 0}


def call(key, system, user):
    body = json.dumps({
        "model": MODEL, "max_tokens": 8000, "system": system,
        "messages": [{"role": "user", "content": user}],
    }).encode()
    for attempt in range(6):
        req = urllib.request.Request(URL, data=body, headers={
            "content-type": "application/json", "x-api-key": key, "anthropic-version": "2023-06-01"})
        started = time.time()
        try:
            with urllib.request.urlopen(req, timeout=600) as resp:
                return json.loads(resp.read()), round(time.time() - started, 1), None
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 529) and attempt < 5:
                STATS["refused"] += 1
                time.sleep(5 + attempt * 10)
                continue
            text = exc.read()[:300].decode("utf-8", "replace") if exc.fp else ""
            return None, round(time.time() - started, 1), f"HTTP {exc.code} {text}"
        except Exception as exc:  # sent and failed: never repeat a possibly billed call
            return None, round(time.time() - started, 1), f"{type(exc).__name__}: {exc}"[:300]
    return None, 0, "refusals exhausted"


def cut(s):
    return s if len(s) <= MAX_DIFF_CHARS else s[:MAX_DIFF_CHARS] + "\n... (diff truncated)"


def main():
    cases_dir, out_dir, samples = sys.argv[1], sys.argv[2], int(sys.argv[3])
    key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not key:
        sys.exit("no ANTHROPIC_API_KEY")
    os.makedirs(out_dir, exist_ok=True)
    prompt = json.load(open(os.path.join(cases_dir, "prompt.json"), encoding="utf-8"))
    cases = [c["case"] for c in json.load(open(os.path.join(cases_dir, "cases.json"), encoding="utf-8"))]

    def run(job):
        case, k = job
        base = os.path.join(cases_dir, case)
        dest = os.path.join(out_dir, f"{case}.{k}.json")
        if os.path.exists(dest):  # a rerun never bills a finished slot again
            return
        read = lambda n: open(os.path.join(base, n), encoding="utf-8", errors="replace").read()
        p, q = cut(read("p.diff")), cut(read("q.diff"))
        a, b = (p, q) if k % 2 == 0 else (q, p)
        values = {"task": read("instruction.md"), "a": a, "b": b}
        user = re.sub(r"\{(task|a|b)\}", lambda m: values[m.group(1)], prompt["user"])  # one pass
        out, secs, err = call(key, prompt["system"], user)
        rec = {"case": case, "sample": k, "p_is": "A" if k % 2 == 0 else "B", "seconds": secs, "error": err}
        if out:
            text = "".join(x.get("text", "") for x in out.get("content", []) if x.get("type") == "text")
            last = text.strip().splitlines()[-1].strip() if text.strip() else ""
            m = re.fullmatch(r"\**ANSWER:\s*([AB])\**", last)
            ok = m is not None and out.get("stop_reason") == "end_turn"
            rec.update(answer=m.group(1) if ok else None, stop=out.get("stop_reason"), usage=out.get("usage"),
                       text=text)
        with open(dest + ".tmp", "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
        os.replace(dest + ".tmp", dest)
        print(case, k, secs, err or rec.get("answer"), flush=True)

    jobs = [(c, k) for c in cases for k in range(samples)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=int(os.environ.get("PROBE_WORKERS", "4"))) as pool:
        list(pool.map(run, jobs))
    print("refused", STATS["refused"], flush=True)


if __name__ == "__main__":
    main()
