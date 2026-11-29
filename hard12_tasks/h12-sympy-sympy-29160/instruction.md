You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

LaTeX printing of FreeGroupElements

Version: 1.15.0.dev (actually it has been a problem for quite a long time, not just 1.15)

Code: Consider calling `latex` on generators of a free group,
```
from sympy.combinatorics import free_group
from sympy.abc import a, b
from sympy import *
_, aa, bb = free_group((a,b))
print(latex(aa))
```

This will cause a RecursionError. As a side effect, displaying the generators of a free group in Jupyter notebooks will cause a RecursionError.

---

Apart from above, I tested calling `latex` over **words** instead of single generators, e.g.,
```
print(aa*bb**3*aa)
print(latex(aa*bb**3*aa))
```
This is the output:
```
a*b**3*a
\left( \left( a, \  1\right), \  \left( b, \  3\right), \  \left( a, \  1\right)\right)
```
Is it better to make `latex` print in a similar way as `str`?
