You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

_use_sudo_login cannot be set as a cli

## Describe the bug

_use_sudo_login cannot be set through the cli.

## To Reproduce
Steps to reproduce the behavior, please include where possible:

#1638, which is an extension of #1374.

## Expected behavior

Like every other option, expected behaviour would be that `_use_sudo_login` can be set as a CLI argument.

## Meta
`pyinfra` was installed through `uv`.

```
    System: Linux
      Platform: Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.39
      Release: 6.6.87.2-microsoft-standard-WSL2
      Machine: x86_64
    pyinfra: v3.7
      click: v8.3.1
      distro: v1.9.0
      gevent: v25.9.1
      jinja2: v3.1.6
      packaging: v26.0
      paramiko: v3.5.1
      pydantic: v2.12.5
      python-dateutil: v2.9.0.post0
      typeguard: v4.5.1
      typing-extensions: v4.15.0
    Executable: /home/tyisi/.local/bin/pyinfra
    Python: 3.12.3 (CPython, GCC 13.3.0)
```
and
```
    System: Linux
      Platform: Linux-6.8.0-101-lowlatency-x86_64-with-glibc2.39
      Release: 6.8.0-101-lowlatency
      Machine: x86_64
    pyinfra: v3.7
      click: v8.3.1
      distro: v1.9.0
      gevent: v25.9.1
      jinja2: v3.1.6
      packaging: v26.0
      paramiko: v3.5.1
      pydantic: v2.12.5
      python-dateutil: v2.9.0.post0
      typeguard: v4.5.1
      typing-extensions: v4.15.0
    Executable: /home/tyisi/.local/bin/pyinfra
    Python: 3.12.3 (CPython, GCC 13.3.0)
```

