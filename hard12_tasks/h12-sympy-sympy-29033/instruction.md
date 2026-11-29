You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Equality of two elements of a free group

Currently, two instances of `FreeGroupElement` are equal if and only if they are in the same group and their word representations are equal. However, sometimes the word representation stored for an instance is not reduced. This leads to a situation where two instances correspond to the same element of the free group but `x==y` gives `False`:

```python
from sympy.combinatorics.free_groups import free_group

F, x, y = free_group("x y")

w = x*y*x**-1
rot = w.cyclic_subword(1, 1 + len(w))

print("w =", w) # w = x*y*x**-1
print("rot =", rot) # rot = y*x**-1*x
print("rot == y ?", rot == y)  # rot == y ? False (Expected True)
print("y*x**-1*x == y ?", y*x**-1*x == y) # y*x**-1*x == y ? True
```

I assume this is not intended, since many defined operations such as multiplication produce reduced words.

There are several possible ways to fix this.

- We can ensure that any instance always stores a reduced word.
- Modify `__eq__` to reduce words before comparison.
- Ensure all operations produce reduced words (seems to achieve the same as the first option in a kind of bad way).

What is the best way to handle this? After receiving an answer I can implement it myself.
