You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Resource creation race condition with OTEL_RESOURCE_ATTRIBUTES env var

Users cannot assume that you can use `OTEL_RESOURCE_ATTRIBUTES` to override some resource attributes created by another resource detector because all the attributes collections by resource detectors are delegated to a thread pool, `OTEL_RESOURCE_ATTRIBUTES` included. The attributes are collected from the env var by `OTELResourceDetector` (`otel` entry point).

To make things simpler for users (like being able to override a value collected by a resource detector) we can probably put `OTELResourceDetector` out of the thread pool since it's not doing anything i/o bound or cpu intensitive and have it override any eventual duplicated collected attributes.
This may clash with the idea that all stable attributes are collected by `OTELResourceDetector` so another option would be to just move the collection of attributes from env vars out of resource detectors. Doing that will remove the ability to ignore env vars though.
