You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Add `Warnings` to the `Project` model

The `Project` model should be updated with the `Warning` mixing.

Warnings, if any, should be listed at the top of the project detail page and highlighted in some way, just after or next to the `Edit` project button (see #17).

As a bonus, it would be nice to have an ⚠️ icon in the list of projects - a new column at the end, for example - indicating the presence of warnings, but this might be a separate issue.

Specific things that should be warned about are:

- The project has no associated funding.
- The phases do not cover the whole project lifetime.
- The phases do not add up to the total number of days for the project.

Other warnings could be added in the future.
