# Pre-registration: flag A/B on the free stealth lane (2026-12-08)

Wheel karox6-6.0.0b3.dev1 (KaroX main 588e269) in both arms; arm karox6b adds ONE flag; same job, same tasks, 3 attempts.
- AB1 (kar0777): `--deadline-notice 600` (existing notice 10 min before the 3550 s limit). Motivation: timeouts with no
  output file / optional work at the cutoff in the loss analysis (ana/a1, a2).
- AB2 (Yahor777): `--baseline-check` (failing pytest ids re-run on the code as the session found it). Motivation:
  pass-to-pass regressions in the loss analysis; earlier bc71 screen GO on the mechanism only.
Sets: night60 first, then rest68 as the replication. Endpoint: solved attempts karox6b - karox6 (equal trials,
INFRA/MISSING reported separately). Earlier lesson: single-run gains <= +5 are noise.
GO = net >= +6 on night60 AND net > 0 on the rest68 replication, with wall per attempt <= 1.10x.
NO-GO = net <= 0 on night60. Anything else: one more replication before deciding.

## AB3 (gore777): candidate c1 wheel karox6-6.0.0b3.dev2 (KaroX cand/c1 b3aaff1) vs 6.0.0b3.dev1
c1 = (a) a contentless final reply ("...", empty) gets a continue notice, at most twice; (b) the agent's bash
commands run with pipefail (exit 141 annotated). Motivation: loss analysis (ana/a1-a4): 1/255 trajectories
abandoned with "...", and 901 pipeline commands in 64% of trajectories showed failing output with exit 0.
Same GO/NO-GO rule as AB1/AB2 (night60 then rest68 replication, net >= +6 then > 0, wall <= 1.10x).
