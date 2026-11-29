You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[bug] replace_requires doesn't work with ranges on input side

### Describe the bug

I'd like to replace `sqlite3/[>=3.44 <4]` with `sqlite3/3.50.4` to ensure that we can use the pre-built version of Qt 6.8.3 from the conancenter.  The [documentation](https://docs.conan.io/2/reference/config_files/profiles.html#replace-requires) doesn't actually mention this use-case but the original [blog post](https://blog.conan.io/2024/02/20/Conan-2-graph-features.html) does so I'm not sure which one is correct.

With the following in `my.profile`:
```
[replace_requires]
# This doesn't work:
#sqlite3/[>.3.44 <4]: sqlite3/3.50.4

# This does:
sqlite3/3.51.0: sqlite3/3.50.4
```

Running `conan graph explain --requires=qt/6.8.3 -pr default -pr my.profile` will fail to replace the sqlite3 requirement using the version range, but will succeed in replacing it if I just specify the version that it resolves to (currently!).  The [sqlite3 requirement specified in the Qt conanfile](https://github.com/conan-io/conan-center-index/blob/088c1800dcea37f3f8ea7486743e93d281df21be/recipes/qt/6.x.x/conanfile.py#L380) is:
`self.requires("sqlite3/[>=3.45.0 <4]")` which overlaps with mine and should match.

### How to reproduce it

_No response_
