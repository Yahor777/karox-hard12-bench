You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

GFQL Cypher: properties(e) on a one-hop MATCH returns the whole binding row, not the relationship's properties

## Summary

On pandas and cuDF, `properties(e)` for a relationship alias in a one-hop pattern renders every column of the binding row (both endpoints' properties and the relationship's, with alias prefixes) instead of only the relationship's properties.

## Repro (develop `08ed27e57`)

```python
import graphistry, pandas as pd
nodes = pd.DataFrame({"id": [1, 2], "name": ["x", "y"]})
edges = pd.DataFrame({"s": [1], "d": [2], "kind": ["k1"]})
g = graphistry.nodes(nodes, "id").edges(edges, "s", "d")
g.gfql("MATCH (n)-[e]->(m) RETURN properties(e) AS p")
```

Observed: one value shaped like `{n: 1, e.kind: 'k1', ..., m.name: 'y', ...}`.

Expected: `{kind: 'k1'}` (the relationship's own properties; whether endpoint columns `s`/`d` appear should match what `properties(r)` returns in the forms that already work).

## Notes

- Found while probing alias identity for #2382; present on develop before that change, so not caused by it.
- Check `properties(n)` and `properties(m)` in the same query, `keys(e)`, and all four engines (pandas, cuDF, Polars, polars-gpu) when fixing; add the passing shapes to the Cypher tests.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01WBbrdr4aMMzda6y3NQuwmr
