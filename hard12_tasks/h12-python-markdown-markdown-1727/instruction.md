You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Parsed tree and source lines stay in memory after convert()

After `Markdown.convert()` serializes the document, the parsed `ElementTree` is still reachable from several places, so it stays in memory through the postprocessors and, on a reused instance, until the next `convert()`. `reset()` doesn't clear any of them:

- `self.parser.root` (`blockparser.py`, set in `parseDocument`)
- `InlineProcessor.parent_map`, which holds every element as a key (`treeprocessors.py`)
- `InlineProcessor.stashed_nodes`
- the local `root` / `newRoot` in `convert()`

`self.lines` (the split source) is also kept on the instance for the whole run and afterwards, though it's only needed until `parseDocument` returns.

Since the docs recommend reusing one instance and calling `reset()` between documents (which is what MkDocs, Pelican etc. do), each instance holds onto the last document's full tree.

Clearing those references once each stage is done with them (set `self.lines = []` after parsing; set `root`, `newRoot` and `self.parser.root` to `None` after serializing; reset `parent_map` and `stashed_nodes` to empty dicts at the end of `InlineProcessor.run`) gives, measured with `tracemalloc` on the repo's own `docs/` folder repeated 1x/4x/16x (median of 5):

| Extensions | Source | Peak during convert | Retained after `reset()` | Time |
|---|---|---|---|---|
| none | 0.29 MiB | 4.1 → 2.9 MiB (−29%) | 2.7 → 0.7 MiB (−74%) | 77 → 73 ms |
| none | 4.66 MiB | 64.0 → 47.2 MiB (−26%) | 43.3 → 10.4 MiB (−76%) | 1602 → 1438 ms |
| extra + toc | 0.29 MiB | 4.8 → 3.3 MiB (−31%) | 3.1 → 0.7 MiB (−77%) | 99 → 93 ms |
| extra + toc | 4.66 MiB | 74.2 → 49.6 MiB (−33%) | 49.1 → 10.7 MiB (−78%) | 1838 → 1854 ms |

("Retained" includes the output string.)

Output is byte-identical: compared over 168 inputs (docs plus test files), with no extensions and with ten built-in extensions, through both a reused instance and `markdown.markdown()`. The full test suite passes, and pymdown-extensions' test suite passes unchanged against it.

The possible compatibility concern is that `md.lines`, `md.parser.root` and the inline processor's `stashed_nodes` / `parent_map` would be empty after `convert()`. None of them is documented, but a third-party extension could read them after conversion. The `md.lines` part can be dropped if that's a concern; it accounts for only a few points of the peak reduction.

I have a branch with this change, a regression test (weakref to the root, fails on master) and a changelog entry. Happy to open a PR if this seems worthwhile.

**AI disclosure:** this was found and implemented with Claude Code (Anthropic's Claude). The tool wrote the code change, the test, the benchmark script and the measurements, and drafted this issue text. I'm responsible for it and will handle any discussion and review myself.

