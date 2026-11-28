You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

M3 follow-up: tighten unknown-alias MATCH route contract in LogicalPlanner

Context: PR #1155 expanded route coverage and is now merged. During review we noted a non-blocking contract risk that was not addressed in that PR.

## Problem
`LogicalPlanner._reject_unsupported_match_shape()` currently allows planning when no MATCH alias appears in `semantic_table` (`has_known_alias == False`), and `_plan_match()` can emit `PatternMatch` with sparse/empty typed schema. This permissive path is useful for some synthetic constructor flows, but it also broadens `logical_plan_route == "planned"` into shapes that may not have sufficient typed alias context once M3 physical planning starts consuming these plans.

## Why this matters now
M2/M3 route metadata is increasingly used as an execution contract. Overly permissive `planned` classification can hide unsupported shapes that should stay explicitly deferred with a reason.

## Desired behavior
Either:
1. Defer unknown-alias MATCH shapes by default in normal query lowering with explicit `logical_plan_defer_reason`, OR
2. Keep permissive planning only for the specific constructor/synthetic flow that requires it, with explicit gating and regression tests that lock that boundary.

## Acceptance criteria
- Unknown-alias MATCH behavior is explicit and scoped (not broad permissive fallback).
- `logical_plan_route` stays `planned` only for shapes with sufficient planner contract context.
- Add focused tests for:
  - normal query path unknown-alias behavior (planned vs deferred as designed)
  - constructor/synthetic exception path if retained
- Route/defer reasons are stable and explicit for unsupported cases.

## References
- PR #1155: https://github.com/graphistry/pygraphistry/pull/1155
- Review comment: https://github.com/graphistry/pygraphistry/pull/1155#issuecomment-4283501434
- Related lane: #1154
