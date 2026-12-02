You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[BUG] Selective unpublish removes unrelated empty workspace folders

### Reproducer

In a workspace with an empty folder that is not owned by the deployment repository, call:

```python
unpublish_all_orphan_items(workspace, item_name_exclude_regex=r".*")
```

The regex excludes every item. No item deletion is selected, but the call still issues `DELETE /folders/{id}` for that unrelated empty folder.

### Cause

`unpublish_all_orphan_items()` applies `item_name_exclude_regex` and `items_to_include` only when building the item deletion list. It then calls `_unpublish_folders()` unconditionally. Folder cleanup considers all empty folders returned by the workspace inventory, not just folders affected by the selected item deletions.

The existing orphan-item tests mock `_unpublish_folders()`, so they do not exercise this interaction.

### Verification

Reproduced against `fabric-cicd` 1.4.0 (commit `f0b40c5`). A controlled test created one disposable empty folder in an owned Fabric workspace, invoked the actual package with DELETE requests intercepted, and observed one folder DELETE candidate and zero item DELETE candidates. The disposable folder was removed separately; no pre-existing resources were modified.

Reproduction: https://github.com/mhatipog/web-operations/actions/runs/41937652525

### Expected behavior / proposed change

When unpublishing with an item filter, only consider empty folders formerly containing selected items, plus their ancestors; recheck the remaining items before deleting. A filter that selects no items must not delete unrelated folders.

This should not change the current *unfiltered* full-workspace cleanup behavior.

A patch with eight focused regressions is prepared in https://github.com/mhatipog/fabric-cicd/tree/fix/scoped-orphan-folder-cleanup-20261105. The non-integration suite passes (1,286 tests, with one unrelated logging-capture test run separately), along with Ruff checks: https://github.com/mhatipog/web-operations/actions/runs/41939665289.

Would this scope distinction be acceptable for `unpublish_all_orphan_items()`? I can submit the patch once the issue is triaged.
