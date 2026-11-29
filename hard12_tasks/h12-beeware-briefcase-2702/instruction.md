You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Cannot install a local requirement with extras on Linux

### Describe the bug

If you specify a path to a local requirement with extras (e.g., `../../path/to/mypkg[extra1,extra2]`), a linux app will fail to build.

### How to reproduce the bug

1. Create a hello world app.
2. Check out a local copy of [`httpx` library](https://github.com/encode/httpx/)
3. Add an app requirement on `../../path/to/httpx[http2]`
4. See error

```
Unable to find local requirement ../../../httpx[http2]`
```

### Minimum example code

```shell

```

### Screenshots

_No response_

### Environment details

- Operating system and version: Any Linux (tested on Fedora 42)
- Python version: Any (tested on 3.13)
- Software versions:
  - Briefcase: 0.3.26+


### Logs

<!-- Paste your log content between the backticks, or upload a file. -->
```

```


### Additional context

The initial error is caused because the path name is correctly identified as a local file path, but the requirement string (including the `[]` component) *isn't* the name of a directory, so it's identified as a package that should be copyable - which it isn't, because the `[]` isn't part of a filename.

The immediate problem can be fixed by processing the requirement to split on the `[` and only checking the "file like" component. 

However, this results in the dependency being installed, but *without* the extra, because local dependencies are converted to sdists, and then "all sdists in the `_requirements` folder" are installed. In the process, the information about the requested extras is lost.

So, we should generate wheels for all local requirements; when we *do* build a local requirement, we should extract the package name from the generated artefact and rewrite the requirements entry as `../path/to/mypkg.whl[extras]`. This will be slightly complicated because we don't get the name of artefact produced as output of `python -m build`; however, we could look for the "most recently modified file" and use `packaging.utils.parse_wheel_filename()` to extract the package name.

