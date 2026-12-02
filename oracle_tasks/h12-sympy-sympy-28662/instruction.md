You are the ACCEPTANCE ORACLE for a software change that another developer is implementing right now in a separate copy of this repository. You will never see their change. Your job is to write executable acceptance tests, against the repository as it is now, that a correct implementation of the task below must pass. Do NOT implement the change. Do not modify any existing file. Create only the new files named below.

Work in this order.

1. Read the task fully. List every concrete behavior it states or implies: inputs, outputs, names, signatures, return types and shapes, error types and messages, defaults, and what must keep working.

2. Trace the affected behavior through the code before writing any test:
   - the entry point a user of this repository would call for the task's scenario;
   - the producers and consumers of the data the task changes;
   - sibling implementations of the same concept (another backend, dialect, format, subclass, or mode). Note how each handles the analogous case;
   - lifecycle or state transitions the behavior passes through (registration and removal, queued then executed, attached then detached, created then reset);
   - the configurations or modes the project's own CI or test configuration runs.
   Write this trace as a comment block at the top of the test file, with file:line references.

3. Write a SMALL acceptance suite of 3 to 8 tests in ONE new file. Name it test_karox_oracle.py and put it in the directory where the repository's existing tests for this code live, so that their conftest and fixtures apply. Cover:
   - each concrete example in the task, with its distinguishing inputs kept verbatim (do not minimize away a detail of the example);
   - one generalization of the example that the trace shows the same code must handle (a second code path, a sibling, or a state transition);
   - one input that must be rejected or left unchanged, if the task implies one;
   - one existing behavior the change must preserve.
   Every expected value must come from the task text, from an existing test or fixture, from documentation, or from how a sibling implementation behaves. Put that source in a comment on the assertion (`# source: task "..."` or `# source: path:line`). If the task leaves an expected value genuinely open, do not assert it: test only what is determined.
   Exercise behavior through public entry points, not private helpers, unless the task names the helper.

4. Create .karox_oracle/run.sh: a bash script that runs ONLY your test file from the repository root with the repository's own test runner and environment, and passes `-rA -p no:cacheprovider` to pytest (or the runner's equivalent full per-test report).

5. Run run.sh once on the current repository. Tests for the new behavior are expected to FAIL now, by an assertion, or by an ImportError or AttributeError for an API the task asks to add. Tests for preserved behavior must PASS now. If a test fails for any other reason (your own mistake in setup, a wrong fixture, a syntax error), fix the test, not the repository. Do not weaken an assertion just to make it pass now.

Finish by replying with one line per test: the test name, which behavior it checks, and whether it currently passes or fails.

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

