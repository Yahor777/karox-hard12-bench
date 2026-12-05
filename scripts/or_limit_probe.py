"""Probe an OpenRouter model's limits with the account key (never printed).

    OPENROUTER_API_KEY=... python3 or_limit_probe.py <model>

1. key info (/api/v1/key): limit, usage, free tier, rate_limit;
2. one tool-call request (does tool use work);
3. a burst of 30 tiny sequential requests: status codes, first 429, rate-limit headers;
4. 8 concurrent tiny requests: how many pass at once.
"""
import concurrent.futures as cf
import json
import os
import sys
import time
import urllib.error
import urllib.request

KEY = os.environ["OPENROUTER_API_KEY"]
MODEL = sys.argv[1]
BASE = "https://openrouter.ai/api/v1"


def call(path, body=None, timeout=120):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers), json.loads(r.read() or b"{}"), time.time() - t
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", "replace")[:300]
        return e.code, dict(e.headers), {"error": text}, time.time() - t
    except Exception as e:  # noqa: BLE001
        return 0, {}, {"error": repr(e)[:200]}, time.time() - t


def rl(h):
    return {k: v for k, v in h.items() if "ratelimit" in k.lower() or k.lower() == "retry-after"}


tiny = {"model": MODEL, "max_tokens": 8, "messages": [{"role": "user", "content": "Reply OK"}]}

s, h, b, _ = call("/key")
print("KEY INFO", s, json.dumps(b.get("data", b))[:600])

tool = {"model": MODEL, "max_tokens": 200, "messages": [{"role": "user", "content": "What is 17*23? Use the calc tool."}],
        "tools": [{"type": "function", "function": {"name": "calc", "description": "evaluate arithmetic",
                   "parameters": {"type": "object", "properties": {"expr": {"type": "string"}}, "required": ["expr"]}}}]}
s, h, b, dt = call("/chat/completions", tool)
msg = (b.get("choices") or [{}])[0].get("message", {})
print("TOOL", s, f"{dt:.1f}s", "tool_calls=", json.dumps(msg.get("tool_calls"))[:200], "err=", b.get("error", "")[:200],
      "provider=", b.get("provider"), "usage=", b.get("usage"))

codes = []
first429 = None
for i in range(30):
    s, h, b, dt = call("/chat/completions", tiny)
    codes.append(s)
    if s == 429 and first429 is None:
        first429 = i + 1
        print("FIRST 429 at request", first429, rl(h), str(b.get("error"))[:300])
    if i in (0, 29):
        print(f"req {i+1}: {s} {dt:.1f}s headers={rl(h)}")
print("SEQ codes", {c: codes.count(c) for c in set(codes)})

with cf.ThreadPoolExecutor(8) as ex:
    res = list(ex.map(lambda _: call("/chat/completions", tiny), range(8)))
print("PAR8 codes", [r[0] for r in res], "errors", [str(r[2].get("error"))[:120] for r in res if r[0] != 200][:2])

s, h, b, _ = call("/key")
print("KEY AFTER", s, json.dumps(b.get("data", b))[:400])
