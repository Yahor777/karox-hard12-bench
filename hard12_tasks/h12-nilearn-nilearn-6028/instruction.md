You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

NiftiMapsMasker takes a large amount of time to perform .transform when using DiFuMo 1024 atlas

<!--Provide a brief description of the bug.-->


<!--Please fill in the following information, to the best of your ability.-->
Nilearn version: 0.8.1

### Expected behavior

Computation is quite long for DiFuMo 1024 on a simple image. I guess there might be some optimizations that could be done to quicken the computation?

### Steps and code to reproduce bug

```python
from nilearn import datasets, input_data

difumo = datasets.fetch_atlas_difumo(dimension=1024, resolution_mm=3)
difumo_masker = input_data.NiftiMapsMasker(maps_img=difumo.maps, verbose=0).fit()

sample_image = datasets.fetch_neurovault_motor_task().images[0]
niftimapsmasker_difumo = difumo_masker.transform(sample_image)
```

