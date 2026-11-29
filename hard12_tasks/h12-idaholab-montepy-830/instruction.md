You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Change default cell importance to 1.0

## Is your feature request related to a problem? Please describe.

<!-- A clear and concise description of what the problem is. Ex. I'm always frustrated when [...] -->

When you create a new cell (e.g., `montepy.Cell()`) it has importances for all particles set to 0. This is generally not the desired importance. `1.0` is a much safer and generally neutral cell importance to use.

## Describe the solution you'd like

<!-- A clear and concise description of what you want to happen. -->

```python
import montepy
cell = montepy.Cell()
assert cell.importance.neutron == 1.0
```

## Describe alternatives you've considered

<!-- A clear and concise description of any alternative solutions or features you've considered.-->

Keep it at `0.0`. However this messed me up quite a few times as well. 
