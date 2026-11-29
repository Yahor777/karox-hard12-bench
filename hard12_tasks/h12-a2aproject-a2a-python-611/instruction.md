You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[Feat]: Support disabling A2A OTEL Instrumentation

### Is your feature request related to a problem? Please describe.

The A2A server instrumentation for OpenTelemetry spans is too verbose. The current way to disable A2A spans is to disable at the export level. The current library disables instrumentation based on [import error only](https://github.com/a2aproject/a2a-python/blob/86c6759ce209db5575d6cf9c6e596d1cb6bf6aa1/src/a2a/utils/telemetry.py#L77)



### Describe the solution you'd like

What I would like to do is disable this at the instrumentation level rather than the export level. This can be done in a few ways; one that may be most simple to users is to configure an environment variable `A2A_OTEL_INSTRUMENTATION` that supports disabling spans for the a2a python library

### Describe alternatives you've considered

- Custom exporter that filters out a2a.server.* spans; this is an antipattern and can cause broken trace trees
- Injecting a custom tracer provider for the a2a-python module

### Additional context

https://github.com/a2aproject/a2a-python/issues/295 identifies that tracing is only done if a tracer is configured. The underlying issue around noisy tracing or disabling tracing is not addressed. 

### Code of Conduct

- [x] I agree to follow this project's Code of Conduct
