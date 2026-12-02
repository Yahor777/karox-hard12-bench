You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[BUG] Semantic Model deployment fails when it depends on a KQLDatabase (publish order)

### Library Version

1.4.0

### Python Version

3.11.14

### Operating System

Linux

### Authentication Method

Azure CLI (az login)

### What is the problem?

A Semantic Model that connects to a KQL Database fails on first deployment to an empty workspace because `KQLDatabase` is published after `SemanticModel` in `SERIAL_ITEM_PUBLISH_ORDER`.

Current relevant order (from `constants.py`):

```
10: ItemType.EVENTHOUSE,
...
13: ItemType.SEMANTIC_MODEL,
...
18: ItemType.KQL_DATABASE,
```

This is the same class of dependency-order issue that has been fixed before in #566 or #628 . 

### Steps to reproduce

1. Create a workspace item set containing an Eventhouse, a child KQLDatabase, and a Semantic Model that references the KQLDatabase.
2. Deploy to an empty workspace using the current SERIAL_ITEM_PUBLISH_ORDER.

### Expected behavior

KQLDatabase is published before the Semantic Model so the reference can resolve and the deployment succeeds.

### Actual behavior

Semantic Model is published before KQLDatabase. The reference cannot be resolved and the deployment fails:
```
Failed to publish SemanticModel 'MySemanticModel': Item type 'KQLDatabase' is invalid or not found in deployed items
```

### Is there an ideal solution?

Move `KQLDatabase` (and related items such as `KQLQueryset`) to immediately after `Eventhouse` and before `SemanticModel`.

Ideally, storage and data-source items should be deployed before anything that consumes them (Semantic Models, Notebooks, Pipelines, etc.).

### Additional context, screenshots, logs, error output, etc

_No response_
