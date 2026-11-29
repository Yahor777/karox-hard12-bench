You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Briefcase fails to package orjson with macOS's universal builds

### Describe the bug

<!-- A clear and concise description of the problem behavior, including what is happening, and what you expected to happen. -->

The [orjson](https://pypi.org/project/orjson/) package cannot be packaged with `universal_build = true` on macOS. The `package` command fails with an error:

```
fatal error: /Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/lipo: /Users/abdo/dev/anki-briefcase-test/helloworld/build/helloworld/macos/app/app_packages.arm64/orjson/orjson.cpython-313-darwin.so and /Users/abdo/dev/anki-briefcase-test/helloworld/build/helloworld/macos/app/app_packages.x86_64/orjson/orjson.cpython-313-darwin.so have the same architectures (x86_64) and can't be in the same fat output file
   | ━━━━━━━━━━━━━━━━━━━━━━━╺━━━━━━━━━━━━━━━━━━━━━━━━━━ 46.9% • 00:02

Unable to create fat library for orjson/orjson.cpython-313-darwin.so
```

### How to reproduce the bug

1. Clone https://github.com/abdnh/briefcase-orjson-issue
2. Run `briefcase package`.


### Minimum example code

```shell
[project]
name = "orjsontest"
version = "0.0.1"
dependencies = [
    "orjson>=3.11.7",
]

# This project was generated with 0.3.26 using template: https://github.com/beeware/briefcase-template @ v0.3.26
[tool.briefcase]
project_name = "Orjson Test"
bundle = "com.example"
url = "https://example.com/orjsontest"
license.file = "LICENSE"
author = "Abdo"
author_email = "example@gmail.com"

[tool.briefcase.app.orjsontest]
formal_name = "Orjson Test"
description = "My first application"
long_description = """More details about the app should go here.
"""
sources = [
    "src/orjsontest",
]
test_sources = [
    "tests",
]

requires = [
    # Add your cross-platform app requirements here
]
test_requires = [
    # Add your cross-platform test requirements here
]

[tool.briefcase.app.orjsontest.macOS]
universal_build = true
requires = [
    # Add your macOS-specific app requirements here
]

[tool.briefcase.app.orjsontest.linux]
requires = [
    # Add your Linux-specific app requirements here
]

[tool.briefcase.app.orjsontest.linux.system.debian]
system_requires = [
    # Add any system packages needed at build the app here
]

system_runtime_requires = [
    # Add any system packages needed at runtime here
]

[tool.briefcase.app.orjsontest.linux.system.rhel]
system_requires = [
    # Add any system packages needed at build the app here
]

system_runtime_requires = [
    # Add any system packages needed at runtime here
]

[tool.briefcase.app.orjsontest.linux.system.suse]
system_requires = [
    # Add any system packages needed at build the app here
]

system_runtime_requires = [
    # Add any system packages needed at runtime here
]

[tool.briefcase.app.orjsontest.linux.system.arch]
system_requires = [
    # Add any system packages needed at build the app here
]

system_runtime_requires = [
    # Add any system packages needed at runtime here
]

[tool.briefcase.app.orjsontest.linux.flatpak]
flatpak_runtime = "org.freedesktop.Platform"
flatpak_runtime_version = "25.08"
flatpak_sdk = "org.freedesktop.Sdk"

[tool.briefcase.app.orjsontest.windows]
requires = [
    # Add your Windows-specific app requirements here
]

# Mobile deployments
[tool.briefcase.app.orjsontest.iOS]
requires = [
    # Add your iOS-specific app requirements here
]

[tool.briefcase.app.orjsontest.android]
requires = [
    # Add your Android-specific app requirements here
]

# Web deployments
[tool.briefcase.app.orjsontest.web]
requires = [
    # Add your web-specific app requirements here
]
```

### Screenshots

_No response_

### Environment details

- Operating system and version: macOS 26.2
- Architecture: arm64
- Python version: 3.13.5
- Software versions:
  - Briefcase: 0.3.26


### Logs

[briefcase.2026_02_13-19_24_25.package.log](https://github.com/user-attachments/files/25346458/briefcase.2026_02_13-19_24_25.package.log)

### Additional context

We're exploring using Briefcase for [Anki](https://github.com/ankitects/anki) and ran into this issue: https://github.com/ankitects/anki/issues/4557
