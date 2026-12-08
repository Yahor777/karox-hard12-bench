"""Probe Meta Model API limits for a model with META_API_KEY (never printed).

    META_API_KEY=... python3 meta_limit_probe.py muse-ember-1.1

models list, one tool call, 30 sequential tiny calls, bursts of 8/16/32 concurrent tiny
calls, one ~60k-token prompt; prints status codes, rate-limit headers, usage, errors.
"""
import concurrent.futures as cf
import json
import os
import sys
import time
import urllib.error
import urllib.request

KEY = os.environ["META_API_KEY"]
MODEL = sys.argv[1] if len(sys.argv) > 1 else "muse-ember-1.1"
BASE = "https://api.meta.ai/v1"


def call(path, body=None, timeout=300):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers), json.loads(r.read() or b"{}"), time.time() - t
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), {"error": e.read().decode("utf-8", "replace")[:400]}, time.time() - t
    except Exception as e:  # noqa: BLE001
        return 0, {}, {"error": repr(e)[:200]}, time.time() - t


def rl(h):
    return {k: v for k, v in h.items() if "ratelimit" in k.lower() or "limit" in k.lower() or k.lower() == "retry-after"}


s, h, b, _ = call("/models")
ids = [m.get("id") for m in b.get("data", [])] if isinstance(b, dict) else []
print("MODELS", s, [i for i in ids if "ember" in str(i) or "muse" in str(i)][:20], str(b.get("error", ""))[:200])

tiny = {"model": MODEL, "max_tokens": 16, "messages": [{"role": "user", "content": "Reply OK"}]}
tool = {"model": MODEL, "max_tokens": 300, "messages": [{"role": "user", "content": "What is 17*23? Use the calc tool."}],
        "tools": [{"type": "function", "function": {"name": "calc", "description": "evaluate arithmetic",
                   "parameters": {"type": "object", "properties": {"expr": {"type": "string"}}, "required": ["expr"]}}}]}
s, h, b, dt = call("/chat/completions", tool)
msg = (b.get("choices") or [{}])[0].get("message", {}) if isinstance(b, dict) else {}
print("TOOL", s, f"{dt:.1f}s", "tool_calls=", json.dumps(msg.get("tool_calls"))[:200], "err=", str(b.get("error", ""))[:300],
      "usage=", b.get("usage"), "headers=", rl(h))

codes, first = [], None
for i in range(30):
    s, h, b, dt = call("/chat/completions", tiny)
    codes.append(s)
    if s != 200 and first is None:
        first = i + 1
        print("FIRST non-200 at", first, s, rl(h), str(b.get("error"))[:300])
    if i in (0, 29):
        print(f"seq {i+1}: {s} {dt:.1f}s headers={rl(h)}")
print("SEQ codes", {c: codes.count(c) for c in set(codes)})

for n in (8, 16, 32):
    t = time.time()
    with cf.ThreadPoolExecutor(n) as ex:
        res = list(ex.map(lambda _: call("/chat/completions", tiny), range(n)))
    print(f"PAR{n} codes", sorted(r[0] for r in res), f"{time.time()-t:.1f}s",
          "errors", [str(r[2].get("error"))[:160] for r in res if r[0] != 200][:2])

big = {"model": MODEL, "max_tokens": 32, "messages": [{"role": "user", "content":
       ("def f%d(x):\n    return x + %d\n" * 1) * 0 + "".join(f"def f{i}(x):\n    return x + {i}\n" for i in range(6000))
       + "\nWhich function adds 4321? Answer with its name only."}]}
s, h, b, dt = call("/chat/completions", big)
print("BIG", s, f"{dt:.1f}s", "usage=", b.get("usage") if isinstance(b, dict) else None, "err=", str(b.get("error", ""))[:300],
      "answer=", str(((b.get("choices") or [{}])[0].get("message") or {}).get("content"))[:80] if isinstance(b, dict) else "")
