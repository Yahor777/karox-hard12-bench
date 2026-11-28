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
