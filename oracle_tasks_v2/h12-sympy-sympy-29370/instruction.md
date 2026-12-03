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

Puiseux ring with integer exponents arithmetic not working as expected

I am having problems in adding puiseux polynomials with negative integer coefficients:

```{code}
import sympy as sp
print(sp.__version__)

from sympy.polys.domains import QQ
from sympy.polys.puiseux import puiseux_ring

R,e,b = puiseux_ring('e b', QQ)

dz=-1-b*e
neg=b/e*dz
dp=dz+neg
````
This returns

```{code}
1.14.0
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[1], line 11
      9 dz=-1-b*e
     10 neg=b[/e](http://localhost:8888/e)*dz
---> 11 dp=dz+neg

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/puiseux.py:614](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/puiseux.py#line=613), in PuiseuxPoly.__add__(self, other)
    612     if self.ring != other.ring:
    613         raise ValueError("Cannot add Puiseux polynomials from different rings")
--> 614     return self._add(other)
    615 domain = self.ring.domain
    616 if isinstance(other, int):

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/puiseux.py:716](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/puiseux.py#line=715), in PuiseuxPoly._add(self, other)
    714 def _add(self, other: PuiseuxPoly) -> PuiseuxPoly:
    715     poly1, poly2, monom, ns = self._unify(other)
--> 716     return self._new(self.ring, poly1 + poly2, monom, ns)

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/puiseux.py:289](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/puiseux.py#line=288), in PuiseuxPoly._new(cls, ring, poly, monom, ns)
    281 @classmethod
    282 def _new(
    283     cls,
   (...)    287     ns: tuple[int, ...] | None,
    288 ) -> PuiseuxPoly:
--> 289     poly, monom, ns = cls._normalize(poly, monom, ns)
    290     return cls._new_raw(ring, poly, monom, ns)

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/puiseux.py:330](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/puiseux.py#line=329), in PuiseuxPoly._normalize(cls, poly, monom, ns)
    327     return poly, None, None
    329 if monom is not None:
--> 330     degs = [max(d, 0) for d in poly.tail_degrees()]
    331     if all(di >= mi for di, mi in zip(degs, monom)):
    332         poly = _div_poly_monom(poly, monom)

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/rings.py:1762](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/polys/rings.py#line=1761), in PolyElement.tail_degrees(f)
   1760     return (ninf,)*f.ring.ngens
   1761 else:
-> 1762     return tuple(map(min, list(zip(*f.itermonoms()))))

TypeError: 'NoneType' object is not iterable
```

Similar 'NoneType' problems arise when I replace the last line with ```print(neg)```, although then there are refs to "printer.pretty(obj)" and derivatives. Replacing "b" by "1", i.e. ```neg=1/e```, gives no error. Also ```neg=1/(b*e)``` has no error. The sympy.__version__=1.14.0
