You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

linter incorrectly limits duplicate requirements entries

The lint-requirements command requires a single unique entry for each entry in a requirements.txt file based on the package name and the marker expression. That rule should only apply to constraints.txt files, not the requirements.txt files, because we want to allow and encourage building multiple versions of a package by specifying entries in the requirements.txt file.

The logic in https://github.com/python-wheel-build/fromager/blob/main/src/fromager/commands/lint_requirements.py#L29 will need to change to only apply the uniqueness rules when looking at a constraints.txt file.

