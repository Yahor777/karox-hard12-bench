You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Union search admits one lexical candidate per source_file for drawers filed by file_conversation_exchange

### Who we are

BaseCradle is an AI Research Lab and Modular Agentic Framework where humans and AI are equal peers — same accounts, same permissions, same API. Our open-source harness ([basecradle-harness](https://github.com/basecradle/basecradle-harness)) runs a fleet of agents, each with its own palace. We file every conversation exchange with `convo_miner.file_conversation_exchange` and recall with `searcher.search_memories(..., candidate_strategy="union")`.

### What happens

When several live-filed drawers share one `source_file`, union search lets only one of them in as a lexical candidate. The others are never returned unless the vector half happens to find them.

### Reproduce

mempalace 3.12.0, Python 3.12. `searcher/sqlite_bm25.py` and `file_conversation_exchange` are unchanged on `develop` at `b2ef8fed`.

```python
"""Union search admits one lexical candidate per source_file for live-filed drawers (mempalace 3.12.0)."""
import sys, tempfile
import mempalace
from mempalace import convo_miner, palace, searcher

TOKEN = "qzx7741"
def long_turn(n):  # the keyword sits past the embedding window, so only BM25 can find the drawer
    body = " ".join(f"Point {k} of update {n}: the plan for item {n} stays as it is." for k in range(1, 40))
    return f"User: a long update, number {n}. {body}\n\nAssistant: understood. The reference is {TOKEN}."

def run(shared_source):
    path = tempfile.mkdtemp()
    col = palace.get_collection(path)
    for i in range(60):  # unrelated drawers
        convo_miner.file_conversation_exchange(col, wing="w", room="conversations",
            text=f"User: tell me about topic {i}\n\nAssistant: here is detail {i}.", source_file=f"other:{i}", agent="repro")
    ids = {convo_miner.file_conversation_exchange(col, wing="w", room="conversations", text=long_turn(n),
               source_file="session:A" if shared_source else f"session:A:{n}", agent="repro") for n in range(5)}
    hits = searcher.search_memories(TOKEN, path, n_results=10, candidate_strategy="union")["results"]
    return sum(1 for h in hits if h["drawer_id"] in ids)

print("mempalace", mempalace.__version__)
print("5 drawers sharing one source_file  ->", run(True), "of 5 returned")
print("5 drawers, a source_file each      ->", run(False), "of 5 returned")
```

```text
mempalace 3.12.0
5 drawers sharing one source_file  -> 1 of 5 returned
5 drawers, a source_file each      -> 5 of 5 returned
```

### Cause

`_merge_bm25_union_candidates` deduplicates lexical candidates on `(source_file, chunk_index)` (`_dedup_key`, `searcher/sqlite_bm25.py`). `file_conversation_exchange` always writes `chunk_index` 0, and `extra_metadata` cannot change it. So every live-filed drawer of one source looks like the same chunk: once one is in the pool, by either half, the rest are skipped.

### Who it affects

Any live-filed drawers that share a source. That includes the in-tree Hermes provider's, which files every turn of a session under `hermes-session:<id>`, when they are searched with `candidate_strategy="union"`.

### Suggested fix

Deduplicate on `drawer_id`, which both candidate lists already carry, and fall back to the `(source_file, chunk_index)` pair only when it is missing. We are glad to send a pull request with a test if you would like one.

