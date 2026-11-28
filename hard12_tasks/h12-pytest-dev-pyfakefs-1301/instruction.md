You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

secrets.randbelow fails with pyfakefs under PyPy

Tested with pypy3.10 under WSL. 

```py
import secrets

def test_random(fs):
    r= secrets.randbelow(42)
```
causes:
```
ERROR tests/test_random - NotImplementedError: /dev/urandom (or equivalent) not found
```

My system:
```
Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.39
Python 3.10.16 (64367dfeb263, Feb 24 2025, 17:31:14)
[PyPy 7.3.19 with GCC 10.2.1 20210130 (Red Hat 10.2.1-11)]
pyfakefs 6.1.6
pytest 9.0.2
```
Works fine with CPython.
