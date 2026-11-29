You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Class-based views: In-person Enrollment server error

View function: https://github.com/cal-itp/benefits/blob/main/benefits/in_person/views.py#L160

## Acceptance Criteria

<!-- Remember to consider edge cases -->

- [ ] Implement as `TemplateView`
- [ ] Apply the mixin from #3108
- [ ] Move any corresponding copy context into [`get_context_data()`](https://docs.djangoproject.com/en/5.1/topics/class-based-views/generic-display/#adding-extra-context)
- [ ] Refactor to class-based tests for all view tests
- [ ] Refactor view tests away from using the test Django `Client` to make requests, instead testing the individual attributes/methods of the view class

## Additional context

<!-- Add any other context about the task here -->

