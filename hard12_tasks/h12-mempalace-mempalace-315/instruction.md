You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Invalid command 'mcp' not recognized


**Environment:**
- `mempalace` version: `3.0.0`
- Python version: `3.12`
- pip version: `26.0.1`
- OS: macOS Sequoia Version 15.7.5 (24G624)

**Command:**
```bash
mempalace mcp
```

**Observed Output:**
```
usage: mempalace [-h] [--palace PALACE] {init,mine,search,compress,wake-up,split,status} ...
mempalace: error: argument command: invalid choice: 'mcp' (choose from init, mine, search, compress, wake-up, split, status)
```

**Expected Behavior:**
- I expected the `mcp` command to be recognized, or to be given a documentation reference or deprecation notice if it no longer exists.

**Steps to Reproduce:**
1. On macOS Sequoia 15.7.5, install mempalace 3.0.0:
    ```bash
    pip install mempalace==3.0.0
    ```
2. Run:
    ```bash
    mempalace mcp
    ```

**Additional Context:**
- `mcp` is not listed in the available commands. 
- Is `mcp` deprecated, replaced, or missing in this version? If so, please update the documentation to clarify.
- If this is the expected behavior, consider improving the CLI error or documentation.
