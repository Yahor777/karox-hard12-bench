You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[bug] cyclonedx_1_4/1_6 list a package twice (duplicate bom-ref) when it is also reached through a visible=False requirement

### Describe the bug

Environment: Windows 11, Python 3.12, Conan 2.30.0 and 2.34.0 (same behaviour).

When a package is required both directly and privately (`visible=False`) by another package, the dependency graph has two nodes for the same reference. That is correct. But `cyclonedx_1_4()` / `cyclonedx_1_6()` (and the `cyclone_1.4` / `cyclone_1.6` deployers) emit one component per graph node, so the SBOM lists the package twice with the same `bom-ref`, and `dependencies` contains the same `ref` twice.

CycloneDX requires every `bom-ref` to be unique within the BOM, so the generated SBOM fails schema validation. Tools that consume it (e.g. Dependency-Track) may reject it.

This is different from #18514 / #18564 (all components sharing the special root id), which are fixed.

Suggested fix: emit one component per `bom-ref` and merge the `dependsOn` lists of nodes with the same `bom-ref`.

### How to reproduce it

`liba/conanfile.py`:

```python
from conan import ConanFile
class Pkg(ConanFile):
    name = "liba"
    version = "1.0"
    package_type = "static-library"
```

`libb/conanfile.py` (requires `liba` privately):

```python
from conan import ConanFile
class Pkg(ConanFile):
    name = "libb"
    version = "1.0"
    package_type = "shared-library"
    def requirements(self):
        self.requires("liba/1.0", visible=False)
```

`app/conanfile.py` (requires `libb` and `liba`):

```python
from conan import ConanFile
class Pkg(ConanFile):
    name = "app"
    version = "1.0"
    package_type = "application"
    requires = "libb/1.0", "liba/1.0"
```

Then:

```bash
conan export liba
conan export libb
conan graph info app --deployer=cyclone_1.6 --deployer-folder=out
python -c "import json; [print(c['bom-ref']) for c in json.load(open('out/sbom-cyclonedx-1.6.json'))['components']]"
```

Output (Conan 2.34.0), `liba` is listed twice with the same `bom-ref`:

```
pkg:conan/libb@1.0?rrev=fce8a79a0eb56d0ae10fc1c5bc62aced
pkg:conan/liba@1.0?rrev=eac4f15f9e87d9c8e438a1ce0c173aea
pkg:conan/liba@1.0?rrev=eac4f15f9e87d9c8e438a1ce0c173aea
```

The `dependencies` section likewise contains `{"ref": "pkg:conan/liba@1.0?rrev=eac4f15f9e87d9c8e438a1ce0c173aea"}` twice.

Expected: `liba` listed once in `components` and once in `dependencies`.

