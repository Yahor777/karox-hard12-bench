You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Native Gateway session transport: a missing `unix` socket makes the turn reconnect forever and Stop can't end it

Follow-up from the independent review of #8902 (the release stage for #8523, shipped in `exp-v0.52.653`). It's in the contributor's transport code, outside the commits that review covered. **The reviewer reproduced it in a sandbox.**

**What happens:** with the opt-in `webui_gateway_session_transport: unix` and a socket path that doesn't exist:
- the relay's connector raises before any `prompt.submit`;
- the generic `except Exception:` in `SessionRelay.run` (`api/gateway_sessions.py` ~449) swallows it;
- the loop reconnects indefinitely, with `gateway-reconnecting` every ≤5 s (~466).

Stop then goes through `SessionRelay.control`, which raises `"Gateway session is reconnecting."` (~222) because no client is attached. The conversation stays busy and the user can't end the turn.

**Probe:** a `SessionRelay` whose connector raises `FileNotFoundError`, with cancel set at 1.5 s. It's still running 6 s later, after 5 reconnect rounds.

**Fix shape (reviewer's):** before the first submission (`not self.attempted and self.receipt is None`), end the turn with a `SessionTransportError` instead of retrying. Keep the indefinite recovery for a turn whose submission was already attempted. A Stop while no client is attached and nothing has been submitted should also end the turn locally rather than raise.

**Scope:** opt-in transport only (`local`/`unix`); the default chat path is unaffected. The #8902 release notes list it as a known issue.

