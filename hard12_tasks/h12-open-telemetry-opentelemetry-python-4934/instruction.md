You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Add __deepcopy__ support to Span and BoundedAttributes

### Is your feature request related to a problem?

I need to export a span to two different collectors, with each collector receiving different attributes (e.g., dropping certain attributes for one collector). Since multiple `SpanProcessor`s receive the same span instance, mutating the span in one processor affects all others.

I attempted to `deepcopy `the span so the processor with mutating logic works with an independent copy:
```
def on_end(self, span: ReadableSpan) -> None:
    span_copy = copy.deepcopy(span)
    # mutate span_copy safely
    self.exporter.export((span_copy,))
```

However, this fails with:
```
TypeError: cannot pickle '_thread.RLock' object
```

## Root Cause
`BoundedAttributes` contains a `threading.RLock`. Since locks cannot be pickled or deep copied, `copy.deepcopy()` fails on any span object.

### Describe the solution you'd like

Add `__deepcopy__ `methods to `BoundedAttributes` and `Span/ReadableSpan` that create new lock instances instead of attempting to copy the existing ones.


### Describe alternatives you've considered

For the time being, I've switched to using a `SimpleSpanProcessor` for one of our collector's exports, but I'd prefer the async benefits of using a `BatchSpanProcessor` if this feature were added.

### Additional Context

_No response_

### Would you like to implement a fix?

Yes

### Tip

<sub>[React](https://github.blog/news-insights/product-news/add-reactions-to-pull-requests-issues-and-comments/) with 👍 to help prioritize this issue. Please use comments to provide useful context, avoiding `+1` or `me too`, to help us triage it. Learn more [here](https://opentelemetry.io/community/end-user/issue-participation/).</sub>
