You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[ENH] Add option to choose default surfacevisualization style for nilearn.plotting.view_img_on_surf

### Is there an existing issue for this?

- [x] I have searched the existing issues

### Describe your proposed enhancement in detail.

Currently, the surface by default will be displayed as inflated. the pial view is only accessible by post-hoc clicking on the button on the bottom left. Could this be directly set when calling the function?

### Benefits to the change

I call this function using a for-loop for multiple ROI sets. Right now it's a little tedious to toggle this view n-times using the GUI

### Pseudocode for the new behavior, if applicable

```python
# insert your code below

```

