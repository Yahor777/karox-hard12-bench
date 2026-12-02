You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[question] Conditionally raise Universal Binaries exception

### What is your question?

Would it be possible to put raising the `raise_on_universal_arch` exception behind a configuration toggle ?
The reason why I'm asking is that I want to build my packages locally using a single profile and I want to benefit from the new feature where I can declare the multiple archs.

While this works for CMake packages out of the box, for the Autotools packages I build it raises the `raise_on_universal_arch` exception even though I have verified that the patch I added to those Autotools recipes, setting the `AutotoolsToolchain().extra_*flags`, works just fine.

```
# apple.profile
[settings]
    os=Macos
    compiler=apple-clang
    build_type=Release
    arch=armv8|x86_64
    compiler.cppstd=23
    compiler.version=15.0
    compiler.libcxx=libc++
```

```
# Autotools patch
def generate(self):
    tc = AutotoolsToolchain(self)
    if self.settings.os == "Macos":
        buildenv = VirtualBuildEnv(self).vars()
        arch_variants = buildenv.get("OSX_ARCH_VARIANTS", "")
        extra_archs = [f"-arch {arch}" for arch in arch_variants.split(";")]
        tc.extra_cflags.extend(extra_archs)
        tc.extra_cxxflags.extend(extra_archs)
        tc.extra_ldflags.extend(extra_archs)
```

### Have you read the CONTRIBUTING guide?

- [x] I've read the CONTRIBUTING guide
