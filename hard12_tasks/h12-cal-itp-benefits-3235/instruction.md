You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Class-based views: In-person context mixin

Most of the in-person views add context data like:

```python
{
    **admin_site.each_context(request),
    "title": f"{self.agency.long_name} | In-person enrollment | {admin_site.site_title}",
}
```

Let's create a mixin to handle this and apply to all current (and future) CBVs for In-person.

## Acceptance Criteria

<!-- Remember to consider edge cases -->

- [ ] Mixin exists in `benefits/in_person/mixins.py`
- [ ] `get_context_data()` calls `super().get_context_data()` and enriches context with the above
- [ ] Existing In-person CBVs that add this context instead inherit from this mixin

## Additional context

<!-- Add any other context about the task here -->

