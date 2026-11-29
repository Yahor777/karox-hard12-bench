You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Removing rejected segmented ROIs (or ROIs with very bad quality) to save space

I'm using neuroconv with the caiman interface, and I'm looking for guidance on how to remove rejected ROIs when converting into NWB. 

**Rationale**: the reason for why such removal is preferred is because the folks who ran the Caiman chose the strategy to have high number of segmented ROIs (1000 - 1500 per plane), then QC them later to only accept 50 - 100 ROIs. Since this is 1-photon with 20Hz recording for ~30 min with 3 planes, the time series of these unwanted ROIs seem to take up quite a lot of space unnecessarily in the resulting NWB file. And since it's continuous values, I suspect compression doesn't help much?

**Potential strategy**: Hence, I was thinking of removing these ROIs in the `PlaneSegmentation` object / table. Would that be sufficient to automatically removing all "traces" of those ROIs from other objects as well, e.g. the time series in `DfOverF` and `Fluorescence`? I suspect it is possible, since they are linked, right? Is it recommended to do this by the way?
