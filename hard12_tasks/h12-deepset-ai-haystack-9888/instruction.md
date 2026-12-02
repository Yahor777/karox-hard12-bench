You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Add `snapshot` and `full_snapshot_file_path` to `BreakpointException`

**Is your feature request related to a problem? Please describe.**
While working on Human-in-the-Loop interruption and confirmation with our Pipeline Breakpoint feature in https://github.com/deepset-ai/haystack-experimental/pull/369, I encountered some pain points.

It would be convenient if `BreakpointException` returned the `snapshot` as an attribute, similar to the recent addition in `PipelineRuntimeError`. Additionally, having the full file path including the file name of the saved snapshot would help, as we currently auto-generate the file name and it's not easy to determine from just the directory path.

**Describe the solution you'd like**
Add `snapshot` and `full_snapshot_file_path` attributes to `BreakpointException` to make it easier for users to locate and work with the snapshot.

**Additional context**
I suggest `full_snapshot_file_path` since `snapshot_file_path` in `Breakpoint` currently only contains the directory path. The `full_` prefix clarifies that this includes both the directory path and the file name.
