You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Use all installed resource detectors by default & remove `OTEL_EXPERIMENTAL_RESOURCE_DETECTORS` env var

### Is your feature request related to a problem?

Currently we rely on the environment variable `OTEL_EXPERIMENTAL_RESOURCE_DETECTORS` to enable resource detectors. This unfortunately requires manual listing all installed resource detectors that are installed to enable them. Which does not have the usability comfort of other auto-instrumentation components.

### Describe the solution you'd like

I would love to see that all detectors are enabled by default when installed like the instrumentation libraries.

### Describe alternatives you've considered

#### setting `OTEL(_EXPERIMENTAL)_RESOURCE_DETECTORS` to `all`
An alternative option is to allow setting the env var to the value `all`. On which all resource detectors will be loaded.


### Additional Context

_No response_

### Would you like to implement a fix?

Yes

### Tip

<sub>[React](https://github.blog/news-insights/product-news/add-reactions-to-pull-requests-issues-and-comments/) with 👍 to help prioritize this issue. Please use comments to provide useful context, avoiding `+1` or `me too`, to help us triage it. Learn more [here](https://opentelemetry.io/community/end-user/issue-participation/).</sub>
