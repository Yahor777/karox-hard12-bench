You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[BUG] nilearn.regions.connected_regions fails badly when the regions size is too small.

### Is there an existing issue for this?

- [x] I have searched the existing issues

### Operating system

- [x] Linux
- [ ] Mac
- [ ] Windows

### Operating system version

- Linux Ubuntu 22.04



### Python version

- [ ] 3.14
- [ ] 3.13
- [x] 3.12
- [ ] 3.11
- [ ] 3.10

### nilearn version

Dev version

### Expected behavior

```python
from nilearn.regions import connected_regions
from nilearn.image import threshold_img
from nilearn.plotting  import view_img

from nilearn.datasets import load_sample_motor_activation_image
map_img = load_sample_motor_activation_image()

percentile = 99.9
min_region_size = 1000

pos_thresholded_img = threshold_img(
        map_img,
        threshold=f"{percentile}%",
        copy=True,
        two_sided=False,
        copy_header=True,
    )
pos_regions_img, pos_index = connected_regions(
    pos_thresholded_img, min_region_size=min_region_size
)
```

The call fails because supra-threshold regions are too small. However, the error message is not explicit.

### Current behavior & error messages

```
<ipython-input-2-0536c0b0e955>:18: UserWarning: Random walker only segments unlabeled areas, where labels == 0. No zero valued areas in labels were found. Returning provided labels.
  pos_regions_img, pos_index = connected_regions(
---------------------------------------------------------------------------
StopIteration                             Traceback (most recent call last)
~/mygit/nilearn/nilearn/image/image.py in concat_imgs(niimgs, dtype, ensure_ndim, memory, memory_level, auto_resample, verbose)
   1780     try:
-> 1781         first_niimg = check_niimg(next(literator), ensure_ndim=ndim)
   1782     except StopIteration:

StopIteration: 

During handling of the above exception, another exception occurred:

TypeError                                 Traceback (most recent call last)
<ipython-input-2-0536c0b0e955> in <module>
     16         copy_header=True,
     17     )
---> 18 pos_regions_img, pos_index = connected_regions(
     19     pos_thresholded_img, min_region_size=min_region_size
     20 )

~/mygit/nilearn/nilearn/regions/region_extractor.py in connected_regions(maps_img, min_region_size, extract_type, smoothing_fwhm, mask_img)
    260         all_regions_imgs.extend(regions)
    261 
--> 262     regions_extracted_img = concat_imgs(all_regions_imgs)
    263 
    264     return regions_extracted_img, index_of_each_map

~/mygit/nilearn/nilearn/image/image.py in concat_imgs(niimgs, dtype, ensure_ndim, memory, memory_level, auto_resample, verbose)
   1781         first_niimg = check_niimg(next(literator), ensure_ndim=ndim)
   1782     except StopIteration:
-> 1783         raise TypeError("Cannot concatenate empty objects")
   1784     except DimensionError as exc:
   1785         # Keep track of the additional dimension in the error

TypeError: Cannot concatenate empty objects
```

### Steps and code to reproduce bug

```python
from nilearn.regions import connected_regions
from nilearn.image import threshold_img
from nilearn.plotting  import view_img

from nilearn.datasets import load_sample_motor_activation_image
map_img = load_sample_motor_activation_image()

percentile = 99.9
min_region_size = 1000

pos_thresholded_img = threshold_img(
        map_img,
        threshold=f"{percentile}%",
        copy=True,
        two_sided=False,
        copy_header=True,
    )
pos_regions_img, pos_index = connected_regions(
    pos_thresholded_img, min_region_size=min_region_size
)
```

The call fails because supra-threshold regions are too small. However, the error message is not explicit.
