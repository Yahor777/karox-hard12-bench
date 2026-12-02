You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[bug] `conan lock merge` drops recipe revisions depending on `--lockfile` order when merging a revisionless reference

### Describe the bug

`conan lock merge` produces different lockfiles depending on `--lockfile` argument order when one lockfile contains a revision-pinned reference (from `conan lock create`) and the other contains the same package/version without `#revision` (for example from `conan lock add --requires=zlib/1.3.1`, as in the [`conan lock merge` docs](https://docs.conan.io/2/reference/commands/lock/merge.html), or from `conan lock create` with an `editable` dependency). Passing the pinned lockfile first keeps `"zlib/1.3.1#<rrev>%<timestamp>"`, whereas passing the revisionless lockfile first drops `#<rrev>%<timestamp>` and writes `"zlib/1.3.1"`, so subsequent `conan install --lockfile` runs resolve a newer recipe revision instead of the locked revision.

Expected behavior: `conan lock merge` handles revisioned and revisionless entries for the same version consistently regardless of `--lockfile` argument order (for example preserving `#revision%timestamp`, or rejecting conflicting entries) instead of keeping the revision in one order and silently dropping it in the other.

In `conan/internal/model/lockfile.py`, `_LockRequires.merge()` checks `if k in self._requires` (where `RecipeReference.__eq__()` treats a revisionless reference as equal to any revisioned reference with the same `name/version`) without replacing the revisionless key when `k.revision` is set or raising an error, unlike `_LockRequires.add()`.

Environment:
- OS: Debian GNU/Linux 12 (x86_64)
- Compiler: GCC 12.2.0
- Conan version: 2.34.0 and 2.35.0-dev (`develop2` at `bffc2b506d7f`)
- Python version: 3.11.2

### How to reproduce it

```sh
mkdir -p repro/zlib repro/app && cd repro

cat > zlib/conanfile.py <<'PY'
from conan import ConanFile
class Zlib(ConanFile):
    name = "zlib"
    version = "1.3.1"
    def package_info(self):
        self.output.info("zlib rev 1")
PY

cat > app/conanfile.py <<'PY'
from conan import ConanFile
class App(ConanFile):
    name = "app"
    version = "1.0"
    requires = "zlib/[>=1.3 <2.0]"
PY

export CONAN_HOME="$PWD/.conan2"
conan profile detect
conan create zlib
conan lock create app --lockfile-out=pinned.lock

sleep 1
sed -i 's/zlib rev 1/zlib rev 2/' zlib/conanfile.py
conan create zlib

conan lock add --requires=zlib/1.3.1 --lockfile-out=partial.lock

conan lock merge --lockfile=pinned.lock --lockfile=partial.lock --lockfile-out=ab.lock
conan lock merge --lockfile=partial.lock --lockfile=pinned.lock --lockfile-out=ba.lock

cat ab.lock
cat ba.lock

conan install app --lockfile=ab.lock -nr
conan install app --lockfile=ba.lock -nr
```

Actual output:

```text
# ab.lock (pinned.lock first): keeps recipe revision
{
    "version": "0.5",
    "requires": [
        "zlib/1.3.1#21798b089c174b538c7074a1d43e445c%1795567028.2363343"
    ],
    "build_requires": [],
    "python_requires": [],
    "config_requires": []
}

# ba.lock (partial.lock first): drops recipe revision
{
    "version": "0.5",
    "requires": [
        "zlib/1.3.1"
    ],
    "build_requires": [],
    "python_requires": [],
    "config_requires": []
}

# conan install app --lockfile=ab.lock -nr
Requirements
    zlib/1.3.1#21798b089c174b538c7074a1d43e445c - Cache
...
zlib/1.3.1: zlib rev 1

# conan install app --lockfile=ba.lock -nr
Requirements
    zlib/1.3.1#a9e968d361da9bd4ffa3bcf7138acb63 - Cache
...
zlib/1.3.1: zlib rev 2
```

Credit: https://ucsbplse.github.io/

