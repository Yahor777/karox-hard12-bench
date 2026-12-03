You are the ACCEPTANCE ORACLE for a software change another developer is implementing in a separate copy of this repository. You will never see their diff. Write a small, high-precision pytest suite against the repository at HEAD that any correct implementation of the task below must pass.

Hard rules:
- Do NOT implement the task or modify any existing file.
- Create ONLY ONE file: `test_karox_oracle.py`, inside the repository's existing test directory for the affected area so existing `conftest.py` and fixtures apply.
- Do NOT create `.karox_oracle/run.sh` or any runner script; the harness runs pytest directly on your file.

Work in this order:

1. **Read the task fully.** List every concrete requirement the task states (inputs, outputs, public API names, error conditions, invariants, preserved behaviour) and note everything it leaves open.

2. **Trace the affected code at HEAD before writing tests.** Inspect and record:
   - the public entry point(s) a user calls for the task's scenario;
   - the producers and consumers of the data or state the task changes;
   - sibling implementations of the same concept (another backend, format, subclass, or mode) and how they handle the analogous case;
   - lifecycle and state transitions the behaviour crosses (created/reset, registered/removed, queued/executed, attached/detached, multi-pass processing);
   - relevant configurations or modes exercised by the repository's own test suite.
   Write this trace as a concise comment block at the top of `test_karox_oracle.py` with `path:line` references.

3. **Write `test_karox_oracle.py`: 1–3 behaviour tests + 1 control test.**
   - **Behaviour tests (1–3):**
     - Test through the **public API only**; never assert on private helpers, internal attributes, or internal object/tree layouts unless explicitly named in the task.
     - Keep distinguishing inputs from task examples verbatim. Use your trace to verify the real end-to-end contract (including downstream consumers or state transitions grounded in the task or HEAD code), without inventing unrequested scope or speculative generalizations.
     - **One behaviour per test:** single setup -> single action -> assertion(s). Place **no actions, interactions, calls, or secondary scenarios after the expected-failing assertion** (an early failure at HEAD masks bugs in unexecuted tail lines).
     - **Prefer relational/property checks** (round-trip/idempotence, invariants, before/after state, acceptance vs. rejection, exception vs. success) over exact string/output renderings, error wording, or unstated names—unless the task explicitly states the exact output.
     - Keep tests deterministic and self-contained (no timing races, arbitrary sleeps, or external network calls).
   - **Control test (1, required):**
     - Tests an existing preserved behaviour and **passes at HEAD**.
     - Must exercise the **same fixtures, helpers, normalizers, accessors, and UI/test scaffolding** as the behaviour tests so any bug in your test code surfaces immediately at HEAD.
   - **Tag every assertion (mandatory):**
     - Put one inline comment on every assertion (`assert`, `pytest.raises`, `assertRaises`, or assertion helper):
       - `# STATED: "<verbatim quote from task>"` (copied character-for-character from the task text)
       - `# DERIVED: <path>:<line> <why>` (derived from HEAD repository code, sibling, or existing test)
     - **GUESSED is forbidden:** if an expected value, name, rendering, external-spec detail, or edge case is neither stated verbatim in the task nor established by HEAD code, omit it.

4. **Run once at HEAD and fix only test bugs.**
   - Run pytest directly on `test_karox_oracle.py` using the repository's existing environment (e.g. `pytest -rA -p no:cacheprovider <path/to/test_karox_oracle.py>`).
   - Every behaviour test must **FAIL at HEAD**—and only by an assertion on the behaviour under test or by `ImportError`/`AttributeError` for a new API explicitly named in the task.
   - The control test must **PASS at HEAD**.
   - If any test fails due to a test bug (syntax/collection error, wrong fixture, helper/normalizer bug, missing UI element, broken accessor), fix only the test and confirm. Never modify repository files, and never weaken an assertion just to make a behaviour test pass at HEAD.

Finish by replying with one line per test: `test_name | behaviour checked | PASS/FAIL at HEAD (failing line and short reason)`.

THE TASK GIVEN TO THE OTHER DEVELOPER:
You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

function group_isomorphism fails for isomorphisms between Fp groups

When running this: 
```
import sys
import traceback

from sympy.combinatorics import free_group
from sympy.combinatorics.fp_groups import FpGroup
from sympy.combinatorics.homomorphisms import is_isomorphic

# Simplified function to run a single isomorphism test
def run_test(test_num, name, G, H, expected_result):
    print(f"\n=== {test_num}. Group {name} ===", flush=True)
    
    try:
        print("Starting is_isomorphic test...", flush=True)
        result = is_isomorphic(G, H)
        
        print(f"Result: {result}", flush=True)
        
        if result != expected_result:
            print(f"❌ FAILURE: Expected {expected_result}, got {result}", flush=True)

    except Exception as e:
        print(f"\n--- CRASH IN TEST {test_num} ---", flush=True)
        print(f"ERROR: {e}", flush=True)
        traceback.print_exc(file=sys.stdout)
        print("--------------------------", flush=True)

# ===================================================================
# --- START OF MAIN SCRIPT ---
# ===================================================================

print("FpGroup Isomorphism Benchmark (SymPy)")

# --- 1. Group S3 (order 6) ---
F, r, s = free_group("r, s")
# G1 = <r, s | r^3, s^2, (sr)^2> (S3)
G1 = FpGroup(F, [r**3, s**2, s*r*s*r])

F2, a, b = free_group("a, b")
# H1 = <a, b | a^2, b^2, (ab)^3> (S3)
H1 = FpGroup(F2, [a**2, b**2, (a*b)**3])
run_test(1, "S3 (order 6) - Isomorphic", G1, H1, expected_result=True)

# --- 2. Group D4 (order 8) ---
n = 4
F, r, s = free_group("r, s")
# G2 = <r, s | r^4, s^2, (sr)^2> (D4)
G2 = FpGroup(F, [r**n, s**2, s*r*s*r])

F2, a, b = free_group("a, b")
# H2 = <a, b | a^2, b^2, (ab)^4> (D4)
H2 = FpGroup(F2, [a**2, b**2, (a*b)**n])
run_test(2, "D4 (order 8) - Isomorphic", G2, H2, expected_result=True)

# --- 3. Group Q8 (order 8) ---
F, i, j = free_group("i, j")
# G3 = <i, j | i^4, i^2=j^2, j^-1 i j = i^-1> (Q8)
G3 = FpGroup(F, [i**4, i**2 * j**-2, j**-1 * i * j * i])

F2, x, y = free_group("x, y")
H3 = FpGroup(F2, [x**4, x**2 * y**-2, y**-1 * x * y * x])
run_test(3, "Q8 (order 8) - Isomorphic", G3, H3, expected_result=True)

# --- 4. Group S4 (order 24) ---
F, a, b = free_group("a, b")
# G4 = <a, b | a^4, b^2, (ab)^3> (S4)
G4 = FpGroup(F, [a**4, b**2, (a*b)**3])

F2, s, t, u = free_group("s, t, u")
# H4 = Coxeter presentation of S4
H4 = FpGroup(F2, [s**2, t**2, u**2, (s*t)**3, (t*u)**3, (s*u)**2])
run_test(4, "S4 (order 24) - Isomorphic", G4, H4, expected_result=True)

# --- 5. Group C2xC2xC2 vs C4xC2 (order 8) ---
F, a, b, c = free_group("a, b, c")
# G5 = C2^3 (Abelian, max order 2)
G5 = FpGroup(F, [a**2, b**2, c**2, a*b*a**-1*b**-1, a*c*a**-1*c**-1, b*c*b**-1*c**-1])

F2, x, y = free_group("x, y")
# H5 = C4 x C2 (Abelian, max order 4)
H5 = FpGroup(F2, [x**4, y**4, x**2*y**-2, x*y*(y*x)**-1])
run_test(5, "C2xC2xC2 vs C4xC2 (order 8) - Not Isomorphic", G5, H5, expected_result=False)

print("\n=== END OF VERIFICATIONS ===")

```

Which is testing various isomorphisms, every call to is_isomorphic results in a crash. This is because is_isomorphic is currently relying on buggy code, specifically on invert. The problems of invert when dealing with Fp groups are described in issue #28593. 

