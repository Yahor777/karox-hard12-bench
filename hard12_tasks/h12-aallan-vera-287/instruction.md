You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Formatter: multi-statement blocks in match arms collapsed to single unparseable line

## Bug

The formatter collapses multi-statement blocks in match arms to a single line that does not parse back. This breaks formatter idempotency.

### Reproduction

A match arm with a multi-statement block:

```vera
Ok(@MdBlock) -> {
  IO.print("hello");
  IO.print("world")
}
```

After formatting, this becomes a single line without braces, which does not parse.

### Additional issue

Comments inside function bodies are repositioned to precede the function declaration during formatting.

### Impact

Workaround: avoid multi-statement blocks in match arms by extracting to helper functions. Applied in `examples/markdown.vera` and `tests/conformance/ch09_markdown.vera` as part of #147.
