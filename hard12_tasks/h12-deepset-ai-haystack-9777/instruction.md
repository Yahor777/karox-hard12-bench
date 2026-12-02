You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Reasoning support in `StreamingChunk`

When working on https://github.com/deepset-ai/haystack-core-integrations/pull/2200, I realized that support for **streaming reasoning text** in Haystack is currently limited.
In that PR, reasoning chunks are only accumulated in `StreamingChunk.meta` for later reconstruction, but they are not actually streamed.

**What needs to be done**
- introduce `reasoning` field in `StreamingChunk` to store reasoning chunks
  - this might be a `str`.
  - investigate if a more complex object is needed by looking at how providers stream reasoning chunks ([Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/streaming#thinking-delta))
- update `print_streaming_chunk` utility function to also print reasoning
