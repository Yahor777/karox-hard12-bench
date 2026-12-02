You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

perf(sqlite_exact): _load_all_vectors peaks at ~3.5x the matrix size while loading

**What happened?**

`SQLiteExactCollection._load_all_vectors` builds the cached matrix with `cur.execute(...).fetchall()`, then a Python list with one array per row, then `np.stack(vecs)`, then `np.linalg.norm(mat, axis=1)`. All of those are alive at the same time, so a full load transiently needs about 3.5x the final matrix, and it happens again after every write that drops the cache (#2907).

Synthetic measurement, `develop` @ 87ae5024 (script below; random vectors, fake drawers), 100,000 rows x 384 dims = 154 MB matrix:

| | peak resident memory above baseline |
|---|---|
| first search (full load) | +542 MB |
| search after a 1-row upsert | +535 MB |

On a hub with about 320k drawers (~1 GB matrix) the same ratio would mean a transient of about 3.5 GB (an estimate, not a measurement), on a machine that is also running the embedder.

**What did you expect?**

A load should need the final matrix plus a small constant: rows streamed into one preallocated array, norms computed per chunk.

**How to reproduce:**

1. Save the script below as `repro_vector_cache.py` (needs `numpy` and `psutil`).
2. `python repro_vector_cache.py --rows 100000 --dim 384` from a checkout.
3. Read the "peak" column for step 1 and for the steps after a 1-row upsert.

With a streaming loader (`COUNT(*)` to size the array, `fetchmany(4096)` to fill it, per-chunk norms; PR to follow) the same script gives +196 MB for the first search (1.3x the matrix) at the same wall time (871 ms). The result is element-for-element identical to today's loader; the PR pins that with a test against the old implementation for 0, 1, 4095, 4096, 4097 and 9000 rows and for dims 2 and 384.

**Environment:**
- OS: Windows 11
- Python version: 3.14.8 (numpy 2.5.4, SQLite 3.50.4)
- MemPal version: develop @ 87ae5024

<details><summary>repro script</summary>

```python
"""Synthetic repro: sqlite_exact full vector load (peak memory) and post-write search latency.

Self-contained: random float32 vectors, fake drawer text, no embedding model, no network.
Run from a checkout:  python repro_vector_cache.py --rows 100000 --dim 384
Needs: numpy, psutil (pip install psutil) to sample resident memory.
"""

import argparse
import tempfile
import threading
import time

import numpy as np
import psutil

from mempalace.backends import PalaceRef
from mempalace.backends.sqlite_exact import SQLiteExactBackend


class PeakRss:
    """Samples resident set size every 5 ms; .peak_delta_mb is peak minus the value at start."""

    def __enter__(self):
        self.proc = psutil.Process()
        self.base = self.peak = self.proc.memory_info().rss
        self.stop = False
        self.t = threading.Thread(target=self._run, daemon=True)
        self.t.start()
        return self

    def _run(self):
        while not self.stop:
            self.peak = max(self.peak, self.proc.memory_info().rss)
            time.sleep(0.005)

    def __exit__(self, *exc):
        self.stop = True
        self.t.join()
        self.peak = max(self.peak, self.proc.memory_info().rss)

    @property
    def peak_delta_mb(self):
        return (self.peak - self.base) / 1e6


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", type=int, default=100_000)
    ap.add_argument("--dim", type=int, default=384)
    args = ap.parse_args()
    rng = np.random.default_rng(0)

    with tempfile.TemporaryDirectory() as tmp:
        backend = SQLiteExactBackend()
        palace = PalaceRef(id=tmp, local_path=tmp)
        col = backend.get_collection(palace=palace, collection_name="drawers", create=True)
        for start in range(0, args.rows, 2000):
            n = min(2000, args.rows - start)
            col.add(
                ids=[f"syn-{start + i:07d}" for i in range(n)],
                documents=[f"synthetic drawer {start + i} about topic {(start + i) % 97}" for i in range(n)],
                metadatas=[{"wing": f"wing-{(start + i) % 7}", "room": "room-a"} for i in range(n)],
                embeddings=rng.standard_normal((n, args.dim), dtype=np.float32).tolist(),
            )
        backend.close_palace(tmp)  # fresh handle: cold vector cache
        col = backend.get_collection(palace=palace, collection_name="drawers", create=False)
        q = rng.standard_normal((1, args.dim), dtype=np.float32).tolist()
        matrix_mb = args.rows * args.dim * 4 / 1e6

        def timed(label, fn):
            with PeakRss() as p:
                t0 = time.perf_counter()
                fn()
                dt = time.perf_counter() - t0
            print(f"{label:<34} {dt * 1000:9.1f} ms   peak +{p.peak_delta_mb:7.0f} MB")

        print(f"rows={args.rows} dim={args.dim} float32 matrix = {matrix_mb:.0f} MB")
        timed("1. first search (full load)", lambda: col.query(query_embeddings=q, n_results=5))
        timed("2. second search (warm)", lambda: col.query(query_embeddings=q, n_results=5))
        for i in range(3):
            col.upsert(
                ids=[f"syn-new-{i}"],
                documents=[f"one more synthetic drawer {i}"],
                metadatas=[{"wing": "wing-0", "room": "room-a"}],
                embeddings=rng.standard_normal((1, args.dim), dtype=np.float32).tolist(),
            )
            timed(f"3.{i} search right after 1-row upsert", lambda: col.query(query_embeddings=q, n_results=5))
        backend.close_palace(tmp)


if __name__ == "__main__":
    main()
```

</details>

