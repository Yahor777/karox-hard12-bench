You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[bug] CMake variables are not properly escaped

### Describe the bug

Conan version: 2.25.2
OS, compiler: Any (but tested on Linux and Windows)
Conan profile: Any (used `conan profile detect`)

When using [`variables` from `CMakeToolchain`](https://docs.conan.io/2/reference/tools/cmake/cmaketoolchain.html#variables) special characters are not properly escaped.
As example, typical Windows paths, that have the appropriate value inside the `conanfile.py` are broken when passed to CMake.

Passing e.g. `D:\new\tool.exe` as a variable, leads to
```
D:
ew      ool.exe
```

This problem does not happen with `CMakeToolchain`-defined cache variables on Linux.
However, on Windows when using cache variables with control characters doesn't work.
But that may be unavoidable and maybe OK.

Solution seems to properly escape variables when writing it to `conan_toolchain.cmake` or use [Bracked arguments](https://cmake.org/cmake/help/latest/manual/cmake-language.7.html#bracket-argument).
However, the closing brackets pattern must still be avoided inside the string and the bracket pattern used (number of `=` chars) chosen accordingly.

### How to reproduce it

`conanfile.py`:
```py
from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, cmake_layout


class Recipe(ConanFile):
    name = "cmake_escape_bug"
    version = "1.0"

    settings = ("build_type")

    def layout(self):
        cmake_layout(self)

    def generate(self):
        some_path = r"D:\new\tool.exe"  # Note the raw string here.
        some_path_wrong = "D:\new\tool.exe"
        self.output.info(f"SOME_PATH: {some_path}")
        self.output.info(f"SOME_PATH_WRONG: {some_path_wrong}")

        tc = CMakeToolchain(self)
        tc.variables["SOME_PATH"] = some_path
        tc.cache_variables["SOME_PATH_CACHE"] = some_path
        tc.variables["SOME_PATH_WRONG"] = some_path_wrong
        tc.cache_variables["SOME_PATH_CACHE_WRONG"] = some_path_wrong
        tc.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure()
```

`CMakeLists.txt`:
```cmake
project(cmake_escape_bug LANGUAGES NONE)
message("SOME_PATH: ${SOME_PATH}")
message("SOME_PATH_CACHE: ${SOME_PATH_CACHE}")
message("SOME_PATH_WRONG: ${SOME_PATH_WRONG}")
message("SOME_PATH_CACHE_WRONG: ${SOME_PATH_CACHE_WRONG}")
```

Snippet from generated `cmake_toolchain.cmake`:
```cmake
set(SOME_PATH "D:\new\tool.exe" CACHE STRING "Variable SOME_PATH conan-toolchain defined")
set(SOME_PATH_WRONG "D:
ew      ool.exe" CACHE STRING "Variable SOME_PATH_WRONG conan-toolchain defined")
```

**Expected/Suggested** snipped from generated `cmake_toolchain.cmake`:
```cmake
set(SOME_PATH "D:\\new\\tool.exe" CACHE STRING "Variable SOME_PATH conan-toolchain defined")
# OR
set(SOME_PATH [=[D:\new\tool.exe]=] CACHE STRING "Variable SOME_PATH conan-toolchain defined")

set(SOME_PATH_WRONG "D:\new\tool.exe" CACHE STRING "Variable SOME_PATH_WRONG conan-toolchain defined")
```

Output (Linux):
```
======== Finalizing install (deploy, generators) ========
conanfile.py (cmake_escape_bug/1.0): Calling generate()
conanfile.py (cmake_escape_bug/1.0): Generators folder: /tmp/cmake_escape_bug/build/Release/generators
conanfile.py (cmake_escape_bug/1.0): SOME_PATH: D:\new\tool.exe
conanfile.py (cmake_escape_bug/1.0): SOME_PATH_WRONG: D:
ew      ool.exe
conanfile.py (cmake_escape_bug/1.0): CMakeToolchain generated: conan_toolchain.cmake
conanfile.py (cmake_escape_bug/1.0):                 CMakeToolchain: Preset 'conan-release' added to CMakePresets.json.
                    (cmake>=3.23) cmake --preset conan-release
                    (cmake<3.23) cmake <path> -G "Unix Makefiles" -DCMAKE_TOOLCHAIN_FILE=generators/conan_toolchain.cmake  -DSOME_PATH_CACHE=D:\new\tool.exe -DSOME_PATH_CACHE_WRONG=D:
ew      ool.exe -DCMAKE_POLICY_DEFAULT_CMP0091=NEW -DCMAKE_BUILD_TYPE=Release
conanfile.py (cmake_escape_bug/1.0): CMakeToolchain generated: /tmp/cmake_escape_bug/build/Release/generators/CMakePresets.json
conanfile.py (cmake_escape_bug/1.0): CMakeToolchain generated: /tmp/cmake_escape_bug/CMakeUserPresets.json
conanfile.py (cmake_escape_bug/1.0): Generating aggregated env files
conanfile.py (cmake_escape_bug/1.0): Generated aggregated env files: ['conanbuild.sh', 'conanrun.sh']

======== Calling build() ========
conanfile.py (cmake_escape_bug/1.0): Calling build()
conanfile.py (cmake_escape_bug/1.0): Running CMake.configure()
conanfile.py (cmake_escape_bug/1.0): RUN: cmake -G "Unix Makefiles" -DCMAKE_TOOLCHAIN_FILE="generators/conan_toolchain.cmake" -DCMAKE_INSTALL_PREFIX="/tmp/cmake_escape_bug" -DSOME_PATH_CACHE="D:\new\tool.exe" -DSOME_PATH_CACHE_WRONG="D:
ew      ool.exe" -DCMAKE_POLICY_DEFAULT_CMP0091="NEW" -DCMAKE_BUILD_TYPE="Release" "/tmp/cmake_escape_bug"
-- Using Conan toolchain: /tmp/cmake_escape_bug/build/Release/generators/conan_toolchain.cmake
SOME_PATH: D:
ew      ool.exe
SOME_PATH_CACHE: D:\new\tool.exe
SOME_PATH_WRONG: D:
ew      ool.exe
SOME_PATH_CACHE_WRONG: D:
ew      ool.exe
-- Configuring done
CMake Warning:
  Value of SOME_PATH contained a newline; truncating


CMake Warning:
  Value of SOME_PATH_CACHE_WRONG contained a newline; truncating


CMake Warning:
  Value of SOME_PATH_WRONG contained a newline; truncating


-- Generating done
CMake Warning:
  Value of SOME_PATH contained a newline; truncating


CMake Warning:
  Value of SOME_PATH_CACHE_WRONG contained a newline; truncating


CMake Warning:
  Value of SOME_PATH_WRONG contained a newline; truncating


-- Build files have been written to: /tmp/cmake_escape_bug/build/Release
```

Output (Windows):
```
======== Calling build() ========
conanfile.py (cmake_escape_bug/1.0): Calling build()
conanfile.py (cmake_escape_bug/1.0): Running CMake.configure()
conanfile.py (cmake_escape_bug/1.0): RUN: cmake -G "Ninja" -DCMAKE_TOOLCHAIN_FILE="generators/conan_toolchain.cmake" -DCMAKE_INSTALL_PREFIX="Z:/cmake_escape_bug" -DSOME_PATH_CACHE="D:\new\tool.exe" -DSOME_PATH_CACHE_WRONG="D:
ew      ool.exe" -DCMAKE_POLICY_DEFAULT_CMP0091="NEW" -DCMAKE_BUILD_TYPE="Release" -DCMAKE_C_COMPILER="cl" -DCMAKE_CXX_COMPILER="cl" "Z:/cmake_escape_bug"
Die Zeichenfolge hat kein Abschlusszeichen: ".
    + CategoryInfo          : ParserError: (:) [], ParentContainsErrorRecordException
    + FullyQualifiedErrorId : TerminatorExpectedAtEndOfString


ERROR: conanfile.py (cmake_escape_bug/1.0): Error in build() method, line 29
        cmake.configure()
        ConanException: Error 1 while executing
```
