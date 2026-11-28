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
