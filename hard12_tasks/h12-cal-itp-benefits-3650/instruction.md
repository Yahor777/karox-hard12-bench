You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Eliminate redundant `SwitchioGroup.group_id` field

All Switchio groups that correspond to a particular enrollment flow use the same group ID; unlike Littlepay groups, they are not agency-specific.

It would be nice, then, to not have to populate a `group_id` field when creating a Switchio group. We should explore where else we can store these common group ID values. My intuition is to add a `switchio_group_id` ~~field~~ property to `EnrollmentFlow`, now that those are global, but there may be other options.


## Acceptance Criteria

<!-- Remember to consider edge cases -->

- [x] A new `switchio_group_id` property is added to `EnrollmentFlow` that returns the universal group ID corresponding to that flow as provided by Enghouse
- [x] The `SwitchioGroup` model's `group_id` is converted from a field to property that pulls it from its `enrollment_flow`
