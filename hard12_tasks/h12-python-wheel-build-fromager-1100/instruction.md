You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

list-overrides: show per-package min_release_age values

## Summary

`list-overrides --details` should include a column showing the per-package `min_release_age` setting so operators can see which packages have cooldown overrides.

## Design

See Phase 2 in the [release cooldown proposal](https://github.com/python-wheel-build/fromager/blob/main/docs/proposals/release-cooldown.md).

## Requirements

- New column for per-package `min_release_age` in `list-overrides --details` output

Ref: #877
