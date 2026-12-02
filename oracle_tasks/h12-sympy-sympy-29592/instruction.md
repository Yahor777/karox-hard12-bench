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

test_refine: test_exp contains tests that misleadingly rely on old instead of new assumptions

- While working with refine(), I noticed that it did not simplify exp(x*I*pi) even when the appropriate assumptions were provided.
```python
>>> from sympy import Symbol, ask, Q, exp, I, pi, refine
>>> from sympy.abc import x
>>> refine(exp(x*2*I*pi))                      # exp(2*I*pi*x)
>>> refine(exp(x*2*I*pi), Q.integer(x))        # exp(2*I*pi*x)   expected 1
>>> refine(exp(x*I*pi), Q.even(x))             # exp(I*pi*x)     expected 1
>>> refine(exp(x*I*pi), Q.odd(x))              # exp(I*pi*x)     expected -1
```

- test_refine.py already has tests for these cases:
```python
def test_exp():
    x = Symbol('x', integer=True)
    assert refine(exp(pi*I*2*x)) == 1
    assert refine(exp(pi*I*2*(x + S.Half))) == -1
    assert refine(exp(pi*I*2*(x + Rational(1, 4)))) == I
    assert refine(exp(pi*I*2*(x + Rational(3, 4)))) == -I
```
- Running these tests show that the cases for 1, -1 are tested:
```python
(sympy-dev) C:\Dev\sympy>pytest sympy/assumptions/tests/test_refine.py::test_exp
=================================================== test session starts ====================================================
platform win32 -- Python 3.11.14, pytest-9.0.2, pluggy-1.6.0
architecture: 64-bit
cache:        yes
ground types: python

rootdir: C:\Dev\sympy
configfile: pyproject.toml
plugins: anyio-4.12.1, hypothesis-6.151.5, doctestplus-1.7.1, split-0.11.0, timeout-2.4.0, xdist-3.8.0
collected 1 item

sympy\assumptions\tests\test_refine.py .                                                                              [100%]

==================================================== 1 passed in 0.14s =====================================================
```
- However, these calls do not simplify as expected, when run interactively in master branch.

- I'm not sure why this happened, or if there's something I missed about how refine() handles these cases. Could someone please clarify?

Code Tested on :
Py version: Python 3.11.14
SymPy version: 1.15.0.dev - master branch
OS: Windows 10
