You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Logs: Severity Text string does not match the spec

### Describe your environment

macOS Tahoe 26.3.1
Python 3.13.7

### What happened?

Same as in https://github.com/open-telemetry/opentelemetry-python/issues/3548, but for `logger.critical` (`CRITICAL` severity text instead of `FATAL` as is described in documentation)

### Steps to Reproduce

Same as in https://github.com/open-telemetry/opentelemetry-python/issues/3548, but replace `logger.warn` with `logger.critical`.

### Expected Result

Severity Text = FATAL as defined [in the spec](https://github.com/open-telemetry/opentelemetry-specification/blob/main/specification/logs/data-model.md#displaying-severity).

### Actual Result

Severity Text = CRITICAL

### Additional context

_No response_

### Would you like to implement a fix?

None

### Tip

<sub>[React](https://github.blog/news-insights/product-news/add-reactions-to-pull-requests-issues-and-comments/) with 👍 to help prioritize this issue. Please use comments to provide useful context, avoiding `+1` or `me too`, to help us triage it. Learn more [here](https://opentelemetry.io/community/end-user/issue-participation/).</sub>
