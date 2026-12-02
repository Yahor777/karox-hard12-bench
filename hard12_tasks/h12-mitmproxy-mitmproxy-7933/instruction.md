You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Could not extract BSD name from mount point

### Problem Description

A clear and concise description of what the bug is.

When editing the request, nothing happened. After exiting mitmproxy, the error logs were printed. 

```
$ mitmproxy
Can't statfs , failed with error -1
Could not extract BSD name from mount point 
$ 
```

However, editing the response worked normally.


### System Information

```raw
Mitmproxy: 12.1.1
Python:    3.13.5
OpenSSL:   OpenSSL 3.5.1 1 Jul 2025
Platform:  macOS-14.7-arm64-arm-64bit-Mach-O
```

### Checklist

- [x] This bug affects the [latest mitmproxy release](https://github.com/mitmproxy/mitmproxy/releases).
