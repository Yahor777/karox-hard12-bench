You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Cypher lowering does not support WITH ... UNWIND after MATCH-introduced graph aliases

## Summary

Resolved on April 3, 2026 by PR #1039.

Direct Cypher support for the exact official `LDBC SNB Interactive` `interactive-complex-6` / `tag-cooccurrence` query is now landed on `master`.

## Resolution

- Final landing PR: #1039
- Final merge commit: `cd7c7bc23ca26a502d2c9f02419f7cc567f8110a`
- Umbrella exploration PR #1022 was superseded and then closed after the landing PR merged
- The staged implementation path that fed the landing PR was:
  - #1027
  - #1028
  - #1029
  - #1032
  - #1034
  - #1035
  - #1036
  - #1037

## Final measured state

As of April 3, 2026:
- the exact official IC6 query passes in-tree on `master`
- the `dgx-spark` host-CPU conformance rerun reports `cypher = ok` for `interactive-complex-6`
- exact host-CPU benchmark artifacts were recorded at:
  - `/home/lmeyerov/Work/pyg-bench/results/runs/dgx-spark-issue-1000-ic6-1037-mergecheck`

Observed benchmark notes on April 3, 2026:
- `cypher`: `ok`
- `gfql`: suite summary still `partial`, but that reflects a separate GFQL adapter/workaround lane and was not part of the direct-Cypher `#1000` closeout
- exact `cypher` direct query latency: `177912.063 ms`
- exact `cypher` rows returned: `0`

## Exact benchmark repro that is now fixed

Residual benchmark repro comment:
- https://github.com/graphistry/pygraphistry/issues/1000#issuecomment-4175109382

Exact official query:
```cypher
MATCH (knownTag:Tag { name: $tagName })
WITH knownTag.id as knownTagId

MATCH (person:Person { id: $personId })-[:KNOWS*1..2]-(friend)
WHERE NOT person=friend
WITH
    knownTagId,
    collect(distinct friend) as friends
UNWIND friends as f
    MATCH (f)<-[:HAS_CREATOR]-(post:Post),
          (post)-[:HAS_TAG]->(t:Tag{id: knownTagId}),
          (post)-[:HAS_TAG]->(tag:Tag)
    WHERE NOT t = tag
    WITH
        tag.name as tagName,
        count(post) as postCount
RETURN
    tagName,
    postCount
ORDER BY
    postCount DESC,
    tagName ASC
LIMIT 10
```

Exact parameters:
- `personId = 4398046511333`
- `tagName = "Carl_Gustaf_Emil_Mannerheim"`

