You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Hang when `shutil.copytree` used with `copy_function` argument

**Describe the bug**
Observed behavior: `pytest` hangs indefinitely when running a test containing `shutil.copytree` with the `copy_function` argument pointing to an `shutil` method, e.g.

* `shutil.copytree(source_dir, target_dir, copy_function=shutil.copy)`
* `shutil.copytree(source_dir, target_dir, copy_function=shutil.copy2)`

With just `shutil.copytree(source_dir, target_dir)`, the test runs to completion as expected.

The hang also occurs when a user-defined function making use of `shutil` is provided to `copy_function`, e.g.

```python
def copy_preserve_ids(source, target):
    """Preserve owner and group IDs of copied files."""
    output = shutil.copy2(source, target) # hangs here
    stat = Path(source).stat()
    shutil.chown(target, user=stat.st_uid, group=stat.st_gid)
    return output

shutil.copytree(source, target, copy_function=copy_preserve_ids)
```

Expected behavior: `pytest` should run to completion.

**How To Reproduce**

Create this file:

```python
# copytree_test.py
import shutil
from pathlib import Path

def test_copy(fs):
    # Set up source and target
    source_dir = "/source_dir"
    target_dir = "/target_dir"
    test_contents = "Test contents"

    source_file = Path(source_dir) / "test.txt"
    target_file = Path(target_dir) / "test.txt"

    fs.create_file(source_file, contents=test_contents)

    # Perform the copy
    shutil.copytree(source_dir, target_dir, copy_function=shutil.copy2) # HANGS
    #shutil.copytree(source_dir, target_dir) # RUNS SUCCESSFULLY

    assert target_file.read_text() == test_contents
```

Then run:

```bash
$ pytest copytree_test.py
================================== test session starts ===================================
platform linux -- Python 3.12.3, pytest-8.4.2, pluggy-1.6.0
rootdir: /home/me/test
plugins: pyfakefs-5.10.0
collected 1 item                                                                         

copytree_test.py

# test does not complete - pytest hangs indefinitely
```

To show the issue is with `copy_function=shutil.copy2`:
* comment out `shutil.copytree(source_dir, target_dir, copy_function=shutil.copy2)`
* uncomment `shutil.copytree(source_dir, target_dir)`

then rerun:

```bash
$ pytest copytree_test.py
================================== test session starts ===================================
platform linux -- Python 3.12.3, pytest-8.4.2, pluggy-1.6.0
rootdir: /home/me/test
plugins: pyfakefs-5.10.0
collected 1 item                                                                         

copytree_test.py .                                                                 [100%]

=================================== 1 passed in 0.01s ====================================
```

**Your environment**

```bash
$ python -c "import platform; print(platform.platform())"
Linux-6.14.0-33-generic-x86_64-with-glibc2.39
$ python -c "import sys; print('Python', sys.version)"
Python 3.12.3 (main, Aug 14 2025, 17:47:21) [GCC 13.3.0]
$ python -c "from pyfakefs import __version__; print('pyfakefs', __version__)"
pyfakefs 5.10.0
$ python -c "import pytest; print('pytest', pytest.__version__)"
pytest 8.4.2
```

