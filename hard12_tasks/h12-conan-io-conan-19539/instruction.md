You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[bug] experimental CPS support does not handle preprocessor definitions properly

### Describe the bug

I am trying out the experimental CPS roundtrip between conan and CMake.
I am using conan 2.25.1.

CPS says that the `definitions` field of a component is a map of string to map of string to nullable string https://cps-org.github.io/cps/schema.html#definitions.

Apparently this is not handled in the conan CPSComponent deserialization but is simply used as if it were a list similar to the cpp_info.defines.

So for my toy example that gives me a CPS file like this:
```
{
  "components" : 
  {
    "dummy_lib" : 
    {
      "definitions" : 
      {
        "*" : 
        {
          "DUMMY" : "1",
...
```
I get:
```
command line: warning C5102: ignoring invalid command-line macro definition '*'
```
and DUMMY is not defined.

### How to reproduce it

_No response_
