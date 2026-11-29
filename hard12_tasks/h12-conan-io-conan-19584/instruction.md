You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[bug] CPS.to_conan() modifies CMake-based package structure

### Describe the bug

Environment: Windows 11, conan 2.25.2

Dear conan team,

I started using CPS for forwarding package information from CMake to conan. The feature is highly appreciated as it closes an important gap (thanks for pushing this forward!). However, there is one small issue that I noticed:

For packages with just one CPS component the to_conan() function does an optimization and "flattens" this into the main library https://github.com/conan-io/conan/blob/31ede7899a5ec791f13e39eb0b5cc2a77f6300d0/conan/cps/cps.py#L261
This also results in changes for the created Cmake targets by CMakeDeps, which in turn enforces changes to the consuming CMakeLists.txt:

`target_link_libraries(myTarget PUBLIC myOtherPkg::myLib)`

has to be changed to

`target_link_libraries(myTarget PUBLIC myLib)`

This hides information (the source package of myLib is not visible anymore) and is problematic when two different packages define the same target.

**Solution proposal**
As I understand that `to_conan()` is a public API which cannot be changed easily I would propose to solve this via configurability.

- Add a new boolean argument (e.g. keep_hierarchy, default: false) to https://github.com/conan-io/conan/blob/31ede7899a5ec791f13e39eb0b5cc2a77f6300d0/conan/cps/cps.py#L237
- Add `and not keep_hierarchy` to the if clause in https://github.com/conan-io/conan/blob/31ede7899a5ec791f13e39eb0b5cc2a77f6300d0/conan/cps/cps.py#L261 

With that users can decide if they want to "flatten" single components while still keeping the existing behavior.

Looking forward to your feedback.

### How to reproduce it

See details above
