You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Base scalars of curvilinear systems are not rendered nicely

As can be seen in the following examples, base scalars containing greek letters are rendered in plain text, both in Latex and in pretty:

```py
from sympy import *
from sympy.vector import CoordSys3D, express
a, b, c = symbols("a:c")
Cart = CoordSys3D("Cart")
S = Cart.create_new("S", transformation="spherical")
C = Cart.create_new("C", transformation="cylindrical")
expr = S.r * S.theta * S.phi
expr
```

<img width="107" height="18" alt="Image" src="https://github.com/user-attachments/assets/6497cebe-a94a-442e-b779-0f31ee257235" />

```py
pretty_print(expr)
# phi_S⋅r_S⋅theta_S
```

For mid-to-long expressions, a lot of space is actually consumed by plain text base scalars, which makes for a more difficult readability:

```py
v4 = a * S.i + b * S.j + c * S.k
r4 = express(v4, C)
r4
```

<img width="1537" height="22" alt="Image" src="https://github.com/user-attachments/assets/6962bcbd-13af-4846-9d2d-4a016fc52ec9" />

```py
pretty_print(r4)
# (a⋅(sin(theta_C)⋅sin(phi_S)⋅sin(theta_S) + sin(theta_S)⋅cos(theta_C)⋅cos(phi_S ↪
# ↪ )) + b⋅(sin(theta_C)⋅sin(phi_S)⋅cos(theta_S) + cos(theta_C)⋅cos(phi_S)⋅cos(t ↪
# ↪ heta_S)) + c⋅(sin(theta_C)⋅cos(phi_S) - sin(phi_S)⋅cos(theta_C))) i_C + (a⋅( ↪
# ↪ -sin(theta_C)⋅sin(theta_S)⋅cos(phi_S) + sin(phi_S)⋅sin(theta_S)⋅cos(theta_C) ↪
# ↪ ) + b⋅(-sin(theta_C)⋅cos(phi_S)⋅cos(theta_S) + sin(phi_S)⋅cos(theta_C)⋅cos(t ↪
# ↪ heta_S)) + c⋅(sin(theta_C)⋅sin(phi_S) + cos(theta_C)⋅cos(phi_S))) j_C + (a⋅c ↪
# ↪ os(theta_S) - b⋅sin(theta_S)) k_C
```

It would be nice if greek letters were rendered as symbols, both in Latex and in pretty.
