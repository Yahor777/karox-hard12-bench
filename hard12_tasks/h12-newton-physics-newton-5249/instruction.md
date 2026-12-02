You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[BUG] Hollow mesh mass properties ignore the requested shell thickness

### Bug Description

For a mesh with `is_solid=False`, `compute_inertia_shape(GeoType.MESH, ..., is_solid=False, thickness=t)` and `add_shape_mesh(..., cfg=ShapeConfig(is_solid=False, margin=t))` ignore `t`. They reuse the mass properties that `Mesh.__init__` cached with the default 1 mm shell, and scale them by volume (s³) although a thin shell scales with area (s²).

### Reproduction Script

```python
import numpy as np, newton
from newton.geometry import compute_inertia_shape

R, rho = 0.5, 1000.0
s = newton.Mesh.create_sphere(radius=R, num_latitudes=128, num_longitudes=128, compute_inertia=False)
hollow = newton.Mesh(s.vertices, s.indices, is_solid=False)
for scale in (1.0, 2.0):
    for t in (0.001, 0.01, 0.05):
        m, _, _ = compute_inertia_shape(newton.GeoType.MESH, (scale,) * 3, hollow, rho, is_solid=False, thickness=t)
        print(scale, t, round(m, 2), round(rho * 4 * np.pi * R**2 * scale**2 * 2 * t, 2))
```

| scale | t | mass on main | thin shell 2ρAt |
|---|---|---|---|
| 1 | 0.001 / 0.01 / 0.05 | 6.28 / 6.28 / 6.28 | 6.28 / 62.8 / 314.2 |
| 2 | 0.001 / 0.01 / 0.05 | 50.25 / 50.25 / 50.25 | 25.1 / 251.3 / 1256.6 |

### Cause

`types.py` (`Mesh.__init__`) caches hollow mass properties with `thickness=0.001`; `inertia.py` (~L780) reuses that cache whenever `src.is_solid == is_solid` and rescales it as a solid, so `thickness` is never used for hollow meshes.

### Proposed fix

Only reuse the cache for solid meshes and recompute hollow meshes with the requested thickness. I have a fix with a regression test ready and can open a PR.

One thing I left alone for you to decide: a mesh shell spans ±t across the surface (total 2t), while hollow primitives use an inward shell of thickness t, so for t = 0.05 a hollow sphere primitive has 141.9 kg and the mesh 314.1 kg.

### System Information

newton main @ 0ced8f84, Warp 1.19.0 (CPU device), Python 3.12.13, NumPy 2.5.3, Ubuntu 22.04.5. Not GPU-specific.

