You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[question] ERROR: Package 'open62541/1.4.14' not resolved: Reference 'open62541/1.4.14#4f1ffaf9cf6e3a3d2366527bf4138a38%1764140285.608425' already exists.

### What is your question?

Hi. Can you help me figure this out?

I have a fork of conan-center-index and attached a CI-job to it to verify the packages that are relevant to us.
This job used to run fine, but it now fails with this error:

```
ERROR: Package 'open62541/1.4.14' not resolved: Reference 'open62541/1.4.14#4f1ffaf9cf6e3a3d2366527bf4138a38%1764140285.608425' already exists.
```

Last Friday I created a PR to sync our local fork with upstream. The run for the merge build succeeded, but the PR has not been completed (still pending review)
It started failing for runs after that.

This job runs on a on-prem computer, so there's caching between jobs. Could that be causing an issue when switching between CCI versions?
open62541/1.4.14 is a recipe with fixes I haven't pushed upstream yet.

> 
compiler.threads=mcf
compiler.version=14.2
os=Windows
[tool_requires]
open62541/*: cmake/[>=3.21 <4], ninja/[>=1.12.1 <2]
[conf]
tools.build:compiler_executables={'cpp': 'C:/msys64/mingw64/bin/g++.exe', 'c': 'C:/msys64/mingw64/bin/gcc.exe'}
tools.cmake.cmaketoolchain:generator=Ninja
tools.microsoft.bash:path=C:/msys64/usr/bin/bash.exe
tools.microsoft.bash:subsystem=msys2
[buildenv]
PATH=+(path)c:/msys64/usr/bin/


======== Computing dependency graph ========
xerces-c/3.3.0@_/_: Checking remote: cci-local
xerces-c/3.3.0@_/_: Checking remote: conancenter
Connecting to remote 'conancenter' anonymously
spdlog/1.15.3@_/_: Checking remote: cci-local
spdlog/1.15.3@_/_: Checking remote: conancenter
fmt/11.2.0: Checking remote: cci-local
fmt/11.2.0: Checking remote: conancenter
cmake/3.31.10: Checking remote: cci-local
cmake/3.31.10: Checking remote: conancenter
ninja/1.13.1: Checking remote: cci-local
ninja/1.13.1: Checking remote: conancenter
open62541pp/0.19.0: Checking remote: cci-local
open62541pp/0.19.0: Checking remote: conancenter
open62541/1.4.14: Checking remote: cci-local
open62541/1.4.14: Checking remote: conancenter
open62541/1.4.14: Retrieving from remote 'cci-local'...
Graph root
    conanfile.py: C:\agent\_work\3\s\conanfile.py
Requirements
    fmt/11.2.0#579bb2cdf4a7607621beea4eb4651e0f - Cache (Updated date) (cci-local)
    open62541pp/0.19.0#1960f53cac3131873651bb41363489b2 - Cache (Updated date) (cci-local)
    spdlog/1.15.3@_/_#3ca0e9e6b83af4d0151e26541d140c86 - Cache (conancenter)
    xerces-c/3.3.0@_/_#1460e1dcbd206b18a0ecf29f0b5ee361 - Cache (conancenter)
Build requirements
    cmake/3.31.10#313d16a1aa16bbdb2ca0792467214b76 - Cache (conancenter)
    ninja/1.13.1#294f8721dbcde145674f7ba44994700e - Cache (Updated date) (cci-local)
Resolved version ranges
    cmake/[>=3.21 <4]: cmake/3.31.10
    ninja/[>=1.12.1 <2]: ninja/1.13.1
Overrides
    open62541/1.4.6: ['open62541/1.4.14']
ERROR: Package 'open62541/1.4.14' not resolved: Reference 'open62541/1.4.14#4f1ffaf9cf6e3a3d2366527bf4138a38%1764140285.608425' already exists.
The system cannot find the path specified.
'cmake' is not recognized as an internal or external command,
operable program or batch file.
'cmake' is not recognized as an internal or external command,
operable program or batch file.
'cmake' is not recognized as an internal or external command,
operable program or batch file.
##[error]Cmd.exe exited with code '1'.
Finishing: Run PrintVersions to demonstrate working app with dependency

```
(venv) C:\agent\_work\3\s>conan list open62541/1.4.14:* -r cci-local
cci-local
  open62541
    open62541/1.4.14
      revisions
        4f1ffaf9cf6e3a3d2366527bf4138a38 (2025-11-26 07:02:42 UTC)
          packages

(venv) C:\agent\_work\3\s>conan --version
Conan version 2.23.0
```



### Have you read the CONTRIBUTING guide?

- [x] I've read the CONTRIBUTING guide
