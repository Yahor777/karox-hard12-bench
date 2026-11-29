You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Create a `Warning` mixing

Often, objects (in particular `Projects`) might be in a not fully correct state. This might be because they are transitioning from another state - e.g. they have just been created and have no phases or funding - or because they really have an issue that went unnoticed.

This issue is about creating a `Warning` mixing that, when added to any model, can gather information on things that need fixing dynamically. It should have two properties as follow:

```python
class Warning:

    @property 
    def has_warnings(self) -> bool:
        """Flag that indicates if there are any warnings."""

    @property 
    def warnings(self) -> list[str]:
        """List of warnings, created dynamically."""
```

The list of warnings should be collected dynamically by running all model methods that start with `_warn_`. These methods all should return `None` if there is no warning, or a string explaining the warning. For example:

```python
def _warn_no_funding(self) -> None | str:
    """Warns if there is no funding associated to the project."""
    if not self.funding_source.exists():
        return "No funding defined for the project."
    return None
```

No specific warning should be implemented at this time, only the mixin.
