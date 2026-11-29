You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[ENH] Plotting should not enforce kwargs if they exist

### Is there an existing issue for this?

- [x] I have searched the existing issues

### Describe your proposed enhancement in detail.

In many nilearn plotting functions there's the option to specify keyword arguments that are utimately passed to the plotting backend (`imshow`, ...). As an example, `plot_matrix` does this:
```python
display = axes.imshow(
    mat, aspect="equal", interpolation="nearest", cmap=cmap, **kwargs
)
```
If an already specified arguments, like `interpolation`, is also specified in the kwargs a syntax error is thrown(`SyntaxError: keyword argument repeated: interpolation`).

I think arguments passed to `kwargs` should replace those by default.

### Benefits to the change

I took the example of `interpolation` because it can be desirable to set interpolation to `'none'` when displaying a matrix if matplotlib's backend is vectorial (e.g. pdf), it reduces file size. That's only an example though, by default matplotlib does interpolation.

### Pseudocode for the new behavior, if applicable

```python
plotting.plot_matrix(mat, interpolation='none') # replaces interpolation='nearest' in axes.imshow

```

