You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[ENH] better error when mask with unmatched affine/shape occur in `intersect_masks`

### Is there an existing issue for this?

- [X] I have searched the existing issues

### Describe your proposed enhancement in detail.

I encountered this when creating a group epi mask for a dataset, all outputs are in native epi space from fMRIPrep. 

Currently the function would raise an error when detecting a mask with unmatched affine/shape from the reference, but no further details.

This is useful, but I will need to almost duplicate the code of this function if they want to catch which image is causing the problem, or find out what's the reference/problematic affine/shape for further diagnosis.

I consider to refactor the code, mostly to separate the sanity check from the mask merging function in the current function.
We can just raise the error with more details, and that will not change the input/ouput spec of the current function. 

### Benefits to the change

Clearer issue with what's going on when encountering an shape / affine mismatch.

### Pseudocode for the new behavior, if applicable

_No response_
