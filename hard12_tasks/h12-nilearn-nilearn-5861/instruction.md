You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

poor error handling when requesting to plot a slice that is out of bound

a bit of an edge case but the error message is not very helpful in this case

```python
from nilearn.plotting import plot_roi

from nilearn.datasets import fetch_atlas_harvard_oxford   

dataset_ho = fetch_atlas_harvard_oxford("cort-maxprob-thr25-2mm")

# fine
plot_roi(
    dataset_ho.filename, display_mode="x", cut_coords=[-100, 100]
)

# fine
plot_roi(
    dataset_ho.filename, display_mode="x", cut_coords=[-100]
)

# fail
plot_roi(
    dataset_ho.filename, display_mode="x", cut_coords=[100]
)
```


```
Traceback (most recent call last):
  File "/home/remi-gau/github/nilearn/nilearn/.venv/lib/python3.10/site-packages/numpy/ma/core.py", line 7052, in min
    return obj.min(axis=axis, fill_value=fill_value, out=out, **kwargs)
AttributeError: 'list' object has no attribute 'min'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/remi-gau/github/nilearn/nilearn/tmp/tmp_er.py", line 15, in <module>
    plot_roi(
  File "/home/remi-gau/github/nilearn/nilearn/nilearn/plotting/image/img_plotting.py", line 878, in plot_roi
    display = _plot_img_with_bg(
  File "/home/remi-gau/github/nilearn/nilearn/nilearn/plotting/image/img_plotting.py", line 260, in _plot_img_with_bg
    display.add_overlay(
  File "/home/remi-gau/github/nilearn/nilearn/nilearn/plotting/displays/_slicers.py", line 347, in add_overlay
    ims = self._map_show(
  File "/home/remi-gau/github/nilearn/nilearn/nilearn/plotting/displays/_slicers.py", line 526, in _map_show
    kwargs["vmin"] = np.ma.min(
  File "/home/remi-gau/github/nilearn/nilearn/.venv/lib/python3.10/site-packages/numpy/ma/core.py", line 7056, in min
    return asanyarray(obj).min(axis=axis, fill_value=fill_value,
  File "/home/remi-gau/github/nilearn/nilearn/.venv/lib/python3.10/site-packages/numpy/ma/core.py", line 5978, in min
    result = self.filled(fill_value).min(
  File "/home/remi-gau/github/nilearn/nilearn/.venv/lib/python3.10/site-packages/numpy/_core/_methods.py", line 48, in _amin
    return umr_minimum(a, axis, None, out, keepdims, initial, where)
ValueError: zero-size array to reduction operation minimum which has no identity
```


