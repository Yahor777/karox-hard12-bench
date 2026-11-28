You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[FEATURE] Support API response collection for unpublish operation

### Use Case / Problem

Response collection feature is currently only scoped to publish operations (`publish_all_items()`).

### Proposed Solution

Add response collection feature to unpublish operations (`unpublish_all_orphan_items()`)

### Alternatives Considered

_No response_

### Impact Assessment

- [ ] This would help me personally
- [ ] This would help my team/organization
- [ ] This would help the broader fabric-cicd community
- [ ] This aligns with Microsoft Fabric roadmap items

### Implementation Attestation

- [x] I understand this feature should maintain backward compatibility (if applicable)
- [x] I understand this feature should not introduce performance regressions for existing workflows
- [x] I acknowledge that new features must follow fabric-cicd's established patterns and conventions

### Implementation Notes

_No response_
