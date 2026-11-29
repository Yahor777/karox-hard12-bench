You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

`Quaternion.log` return `nan` in corner case

## Description
`Quaternion.log` returns `nan` in the vector components when the input quaternion is purely real, e.g. `Quaternion(r, 0, 0, 0)` with `r > 0`. For these inputs the logarithm should be purely real (`Quaternion(log(r), 0, 0, 0)`), but the implementation divides by `vector_norm`, which becomes zero, producing `0/0`. This affects common workflows that log identity or real-valued quaternions.

```python
from sympy import Quaternion

q = Quaternion(1, 0, 0, 0)
print(q.log())
```

```python
0 + nan*i + nan*j + nan*k
```

## Easy fix:
```diff
diff --git a/sympy/algebras/quaternion.py b/sympy/algebras/quaternion.py
--- a/sympy/algebras/quaternion.py
+++ b/sympy/algebras/quaternion.py
@@
-        vector_norm = sqrt(q.b**2 + q.c**2 + q.d**2)
-        q_norm = q.norm()
-        a = ln(q_norm)
-        b = q.b * acos(q.a / q_norm) / vector_norm
-        c = q.c * acos(q.a / q_norm) / vector_norm
-        d = q.d * acos(q.a / q_norm) / vector_norm
+        vector_norm = sqrt(q.b**2 + q.c**2 + q.d**2)
+        q_norm = q.norm()
+        a = ln(q_norm)
+
+        if vector_norm.is_zero or vector_norm == 0:
+            return Quaternion(a, 0, 0, 0)
+
+        angle_over_norm = acos(q.a / q_norm) / vector_norm
+        b = q.b * angle_over_norm
+        c = q.c * angle_over_norm
+        d = q.d * angle_over_norm
```

## Sympy versions tested on:
1.14.0

## Operating systems tested on:
Linux
