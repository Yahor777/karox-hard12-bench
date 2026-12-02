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
