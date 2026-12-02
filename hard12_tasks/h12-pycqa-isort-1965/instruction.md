You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

`lines_before_import` is being ignored for files that only contain imports and comments

```python
from a import b
```
as well as
```python
# comment
from a import b
```

if run with `lines_before_imports = 2` they  should result in
```python
 
 
from a import b
```
(ignore the spaces in the empty lines, they are needed for GH to display leading empty lines)

and 
```python
# comment


from a import b
```

respectively, but they don't. If you add any non-import statement to the files (e.g., `foo = bar`) the output is as expected.
