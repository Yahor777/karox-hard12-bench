You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Update copy on `/eligibility` view

This builds on the research in https://github.com/cal-itp/benefits/issues/3437 and the model definition in https://github.com/cal-itp/benefits/issues/3530.

The copy on `/eligibility` needs to be slightly different if the primary active agency for the current user is associated with any groups.

Proposed new copy for this case:

> `{short_name}` and nearby transit providers offer reduced fares to riders who qualify. You can enroll in only one transit benefit program.

## Acceptance Criteria

<!-- Remember to consider edge cases -->

- [ ] The copy on this view is updated only if the primary active agency for the current user is associated with any groups.

## Additional context

- [In progress design for this view](https://www.figma.com/design/SeSd3LaLd6WkbEYhmtKpO3/Benefits--Full-Application-?node-id=22702-1879&m=dev)

