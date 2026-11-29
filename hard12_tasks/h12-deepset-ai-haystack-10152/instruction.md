You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Return empty text handle on no match for RegexTextExtractor

**Is your feature request related to a problem? Please describe.**
If `RegexTextExtractor` doesn't find a match, it returns an empty dict `{}` which cannot be processed further in the pipeline (?), essentially dead-ends.

**Describe the solution you'd like**
Would be good to return `{"captured_text": ""}` instead which can then be processed downstream (e.g. through a ConditionalRouter that checks `captured_text`). Alternatively, an explicit `no_match` output could also be fine.

The run method docstring mentions `return_empty_on_no_match` (which when False would return the empty match) but that is not a param for the class.
