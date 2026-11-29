You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

error for failed resolution with custom resolver is misleading

Downstream we are building llama-stack from a fork using a git repo tag resolver. However, when we tried to build a version for which the tag was not present, the error message talked about pypi.org and sdists, without mentioning that it was using a custom resolver.

```
16:32:02 ERROR llama-stack: ERROR: Unable to resolve requirement specifier llama-stack with constraint llama-stack==0.2.22.1+rhai0 because found no match for llama-stack, limiting search to sdists, in cache or at https://pypi.org/simple
```

