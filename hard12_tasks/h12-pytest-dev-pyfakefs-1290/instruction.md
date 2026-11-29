You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Path.expanduser() does not work properly on Posix system with "is_windows_fs=True"

**Describe the bug**
Path.expanduser() does not mimic windows behaviour if used on Posix system with "is_windows_fs=True".
Meanwhile `Path.home()` (mostly) works properly.

**How To Reproduce**
```
from unittest.mock import patch
from pyfakefs.fake_filesystem import FakeFilesystem
from pathlib import Path
import os
@patch.dict(os.environ, {"USERPROFILE": "C:/Users/user"})
@patch.dict(os.environ, {"HOME": "/home/user"})
def test(fs):
    fs.is_windows_fs = True
    actual_path = Path("~/stuff/test.txt")
    print(actual_path.expanduser())
    print(Path.home())


```
Run on a posix machine prints

```
 ~\stuff\test.txt
C:Users\user

```

While doing

```
from pathlib import Path
actual_path = Path("~/stuff/test.txt")
print(actual_path.expanduser())
print(Path.home())

```

one an actual windows machine gives

```
C:\Users\user\stuff\test.txt
C:\Users\user

```

**Your environment**
Please run the following in the environment where the problem happened and
paste the output.
```bash
python -c "import platform; print(platform.platform())"
python -c "import sys; print('Python', sys.version)"
python -c "from pyfakefs import __version__; print('pyfakefs', __version__)"
python -c "import pytest; print('pytest', pytest.__version__)"
Linux-5.15.167.4-microsoft-standard-WSL2-x86_64-with-glibc2.35
Python 3.11.10 (main, Jan 19 2025, 10:43:07) [GCC 11.4.0]
pyfakefs 5.10.2
pytest 8.4.2
```

