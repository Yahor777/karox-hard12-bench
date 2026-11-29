You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

PSyclone sets log level for root logger, not the PSyclone logger

The PSyclone command line options (and their default, especially logging off) are set on the root level python logger, NOT the PSyclone logger. As a result, by default PSyclone will disable all logging output, which resulted in logging message from application scripts (information about errors) being suppressed.

Instead, PSyclone should only set the logger details for PSyclone based logger (which will allow the application to decide what to do with their logging).

Marking this as bug, since it apparently causes LFRic transmutation scripts to hide all error messages, and there might be quite a few of them :(
