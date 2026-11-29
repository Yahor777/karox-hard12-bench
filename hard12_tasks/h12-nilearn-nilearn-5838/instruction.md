You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Generating NiftiMasker report after `fit_transform` complains that `No image provided to fit` if a mask_img was provided at init

```python
from nilearn.datasets import load_mni152_gm_mask, load_sample_motor_activation_image
from nilearn.maskers import NiftiMasker

stat_img = load_sample_motor_activation_image()

# no mask_img and fit_transform : OK
nifti_masker = NiftiMasker()
fmri_masked = nifti_masker.fit_transform(stat_img)
report = nifti_masker.generate_report()

# mask_img and fit : OK
nifti_masker = NiftiMasker(mask_img=load_mni152_gm_mask())
fmri_masked = nifti_masker.fit(stat_img)
report = nifti_masker.generate_report()

# mask_img and fit_transform :  Warning
nifti_masker = NiftiMasker(mask_img=load_mni152_gm_mask())
nifti_masker.fit_transform(stat_img)
report = nifti_masker.generate_report()
```

```
UserWarning: No image provided to fit in NiftiMasker. Setting image to mask for reporting.
  report = nifti_masker.generate_report()
```
