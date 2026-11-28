You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

fix: invalid role arn crashes with attributeerror instead of returning invalidparameterexception

## Description

When `arn` does not match the expected IAM role pattern, `match` is `None`, but the code immediately calls `match.group("partition")`. This raises `AttributeError` and returns a 500-style failure path instead of the intended `InvalidParameterException`. Concrete impact: malformed user input can crash request handling rather than producing a controlled validation error.

**Severity**: `high`
**File**: `moto/eks/utils.py`

## Expected Behavior

The code should handle this case properly to avoid unexpected errors or degraded quality.
