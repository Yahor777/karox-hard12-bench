You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[New Format]: Older MountainSort MDA sortings file format

### What format would you like to see added to NeuroConv?

Older versions of MountainSort (versions 4 and earlier, I believe) generated a `firings.mda` file that contains channel indices, spike times, and unit ids.

SpikeInterface can read this. It would be nice if NeuroConv could also support this.

### Does the format have any documentation?

https://mountainsort.readthedocs.io/en/latest/first_sort.html#format-of-the-firings-mda

### Existing APIs for format

See spikeinterface sorting extractor

### Do you have any example files you are willing to share?

I can ask the lab that i am working with, but given how popular mountainsort is/was, I am surprised to not see it here: https://gin.g-node.org/NeuralEnsemble/ephy_testing_data. Maybe it is under a different folder?

### Do you have any interest in helping implement the feature?

Yes.

### Code of Conduct

- [x] I agree to follow this project's [Code of Conduct](https://github.com/catalystneuro/neuroconv/blob/main/.github/CODE_OF_CONDUCT.rst)
- [x] Have you ensured this bug was not already [reported](https://github.com/catalystneuro/neuroconv/issues)?
