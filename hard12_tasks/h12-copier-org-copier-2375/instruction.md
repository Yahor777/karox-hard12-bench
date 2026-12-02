You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Failed to `run_copy` when destination is a gcsfuse mounted path

### Describe the problem

I am running a Google Batch job where I need to copy a file/folder to a mounted path by [gcsfuse](https://cloud.google.com/storage/docs/cloud-storage-fuse/overview), from a Google Storage bucket.

```python
Traceback (most recent call last):
  File "/opt/conda/lib/python3.10/site-packages/mypackage/myfile.py", line 160, in myfunc
    run_copy(
  File "/opt/conda/lib/python3.10/site-packages/copier/_main.py", line 1449, in run_copy
    with Worker(src_path=src_path, dst_path=Path(dst_path), **kwargs) as worker:
  File "/opt/conda/lib/python3.10/site-packages/copier/_main.py", line 272, in __exit__
    raise value
  File "/opt/conda/lib/python3.10/site-packages/copier/_main.py", line 1450, in run_copy
    worker.run_copy()
  File "/opt/conda/lib/python3.10/site-packages/copier/_main.py", line 96, in _wrapper
    return func(*args, **kwargs)
  File "/opt/conda/lib/python3.10/site-packages/copier/_main.py", line 1048, in run_copy
    self._render_template()
  File "/opt/conda/lib/python3.10/site-packages/copier/_main.py", line 734, in _render_template
    self._render_file(src_relpath, dst_relpath, extra_context=ctx or {})
  File "/opt/conda/lib/python3.10/site-packages/copier/_main.py", line 788, in _render_file
    dst_abspath.chmod(src_mode)
  File "/opt/conda/lib/python3.10/pathlib.py", line 1191, in chmod
    self._accessor.chmod(self, mode, follow_symlinks=follow_symlinks)
PermissionError: [Errno 1] Operation not permitted: '/mnt/disks/mounted/public/assets/ccs.css'
```

It looks like it is not allowed to `chmod` on gcsfused-mounted files.

Can we have an argument, say `keep_src_mode`, to turn this behavior off?


### Template

Not related to a template.

### To Reproduce

_No response_

### Logs

```console

```

### Expected behavior

The files to be copied successfully to gcsfuse-mounted paths.

### Screenshots/screencasts/logs

_No response_

### Operating system

Linux

### Operating system distribution and version

Ubuntu 22.04

### Copier version

9.9.1 

### Python version

Python 3.10.15

### Installation method

pip+pypi

### Additional context

_No response_
