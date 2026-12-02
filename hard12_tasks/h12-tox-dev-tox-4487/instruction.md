You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Sdist extraction keeps archive file modes and owners on Python 3.11.0 to 3.11.3

On CPython 3.11.0 to 3.11.3, tox extracts source distributions (sdists) without the `data` extraction filter. The extracted files keep the archive's mode bits, so a member stored as `0o4777` lands setuid and world-writable, and when tox runs as root they also keep the archive's owner and group. On every other supported interpreter tox applies the `data` filter, which strips those bits and owners.

### Affected code

- [`safe_extractall`](https://github.com/tox-dev/tox/blob/6aa26c8acf9df2885db95ad3a645eac1c326ee21/src/tox/tox_env/python/virtual_env/package/util.py#L175-L204) uses `extractall(filter="data")` when `tarfile.data_filter` exists, and otherwise checks each member's path and calls [`tar.extract(member)`](https://github.com/tox-dev/tox/blob/6aa26c8acf9df2885db95ad3a645eac1c326ee21/src/tox/tox_env/python/virtual_env/package/util.py#L204) with no filter.
- Callers: the sdist given by `--installpkg` or `package_glob` ([`cmd_builder.py` L155](https://github.com/tox-dev/tox/blob/6aa26c8acf9df2885db95ad3a645eac1c326ee21/src/tox/tox_env/python/virtual_env/package/cmd_builder.py#L155)), and the sdist built for `package = sdist-wheel` ([`pyproject.py` L525](https://github.com/tox-dev/tox/blob/6aa26c8acf9df2885db95ad3a645eac1c326ee21/src/tox/tox_env/python/virtual_env/package/pyproject.py#L525)).

### Mechanism

tox requires Python 3.11 or later. CPython added [extraction filters](https://docs.python.org/3/library/tarfile.html#extraction-filters) in 3.12 and backported them to 3.11.4, so on 3.11.0 to 3.11.3 `hasattr(tarfile, "data_filter")` is false and `safe_extractall` takes the fallback. The fallback was added in #4316 to stop links escaping the destination; it does nothing about metadata. Without a filter, [`TarFile.extract`](https://docs.python.org/3/library/tarfile.html#tarfile.TarFile.extract) applies the member's stored mode, and as root also its uid and gid. The [`data` filter](https://docs.python.org/3/library/tarfile.html#tarfile.data_filter) clears group and other write bits, setuid, setgid and sticky bits, and ignores the stored owner.

```mermaid
flowchart LR
    S[sdist member mode 0o4777, uid 4242] --> P{tarfile.data_filter}
    P -- missing, 3.11.0 to 3.11.3 --> B[extract keeps 0o4777, and uid 4242 as root]
    P -- present --> R[data filter: 0o755, current user]
    classDef bad fill:#ffd6d6,stroke:#c1121f,color:#5c0000;
    classDef ok fill:#d8f3dc,stroke:#2d6a4f,color:#1b4332;
    class B bad;
    class R ok;
```

### Reproduction

**repro.py** builds an archive with a `0o777` directory and a `0o4777` file, both owned by uid and gid 4242, and extracts it with `safe_extractall`:

```python
import io
import os
import sys
import tarfile
import tempfile
from pathlib import Path

from tox.tox_env.python.virtual_env.package.util import safe_extractall

print("python", sys.version.split()[0], "data_filter:", hasattr(tarfile, "data_filter"), "euid:", os.geteuid())
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode="w:gz") as tar:
    for name, kind, mode in (("pkg-1.0", tarfile.DIRTYPE, 0o777), ("pkg-1.0/setup.py", tarfile.REGTYPE, 0o4777)):
        info = tarfile.TarInfo(name)
        info.type, info.mode, info.uid, info.gid = kind, mode, 4242, 4242
        data = b"print('hi')\n" if kind == tarfile.REGTYPE else b""
        info.size = len(data)
        tar.addfile(info, io.BytesIO(data))
buf.seek(0)
dest = Path(tempfile.mkdtemp())
with tarfile.open(fileobj=buf, mode="r:gz") as tar:
    safe_extractall(tar, dest)
for p in (dest / "pkg-1.0", dest / "pkg-1.0" / "setup.py"):
    st = p.stat()
    print(p.relative_to(dest), oct(st.st_mode & 0o7777), st.st_uid, st.st_gid)
```

**run.sh** installs tox from a checkout into the `python:3.11.3-slim` and `python:3.11.4-slim` images and runs the script as root and as an unprivileged user:

```sh
#!/bin/sh
# usage: run.sh <tox-src-dir> <dir-with-repro.py>
for v in 3.11.3 3.11.4; do
  echo "######## python:$v-slim"
  docker run --rm --security-opt label=disable -v "$1":/src:ro -v "$2":/r:ro "python:$v-slim" sh -c '
    cp -r /src /tmp/tox && SETUPTOOLS_SCM_PRETEND_VERSION=4.67.17 pip install -q --root-user-action=ignore /tmp/tox 2>&1 | tail -2
    echo "== root"; python -I /r/repro.py
    useradd -m u; echo "== non-root"; su u -c "python -I /r/repro.py"'
done
```

Run with `sh run.sh <tox checkout> <dir with repro.py>` on commit 6aa26c8acf9df2885db95ad3a645eac1c326ee21 (4.67.17). Output, pip notices trimmed:

```
######## python:3.11.3-slim
== root
python 3.11.3 data_filter: False euid: 0
pkg-1.0 0o777 4242 4242
pkg-1.0/setup.py 0o4777 4242 4242
== non-root
python 3.11.3 data_filter: False euid: 1000
pkg-1.0 0o777 1000 1000
pkg-1.0/setup.py 0o4777 1000 1000
######## python:3.11.4-slim
== root
python 3.11.4 data_filter: True euid: 0
pkg-1.0 0o755 0 0
pkg-1.0/setup.py 0o755 0 0
== non-root
python 3.11.4 data_filter: True euid: 1000
pkg-1.0 0o755 1000 1000
pkg-1.0/setup.py 0o755 1000 1000
```

Expected: the fallback produces what the `data` filter produces on 3.11.4, `0o755` owned by the user running tox, or tox refuses to extract on interpreters without `tarfile.data_filter`.

### Impact

Users who run tox on CPython 3.11.0 to 3.11.3 and install an sdist whose members carry group- or world-writable or setuid bits get those bits in `.tox/<env>/tmp/sdist-extract`. The stored owner only applies when tox runs as root. This is a bug rather than a vulnerability: tox then runs the extracted tree's own build backend, so whoever wrote the archive already runs code as the tox user and can set any mode or owner that user can.

- Reproducibility: moderate. One call shows it, but only on CPython 3.11.0 to 3.11.3; every other supported interpreter takes the filtered path.
- Exposure: unlikely. It needs one of those four patch releases and an sdist with unusual member modes.

### Credits

Reported by oss-scanner as ANT-2026-0DLU7ROO.

