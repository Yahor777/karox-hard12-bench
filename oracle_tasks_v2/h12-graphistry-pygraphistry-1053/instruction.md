You are the ACCEPTANCE ORACLE for a software change another developer is implementing in a separate copy of this repository. You will never see their diff. Write a small, high-precision pytest suite against the repository at HEAD that any correct implementation of the task below must pass.

Hard rules:
- Do NOT implement the task or modify any existing file.
- Create ONLY ONE file: `test_karox_oracle.py`, inside the repository's existing test directory for the affected area so existing `conftest.py` and fixtures apply.
- Do NOT create `.karox_oracle/run.sh` or any runner script; the harness runs pytest directly on your file.

Work in this order:

1. **Read the task fully.** List every concrete requirement the task states (inputs, outputs, public API names, error conditions, invariants, preserved behaviour) and note everything it leaves open.

2. **Trace the affected code at HEAD before writing tests.** Inspect and record:
   - the public entry point(s) a user calls for the task's scenario;
   - the producers and consumers of the data or state the task changes;
   - sibling implementations of the same concept (another backend, format, subclass, or mode) and how they handle the analogous case;
   - lifecycle and state transitions the behaviour crosses (created/reset, registered/removed, queued/executed, attached/detached, multi-pass processing);
   - relevant configurations or modes exercised by the repository's own test suite.
   Write this trace as a concise comment block at the top of `test_karox_oracle.py` with `path:line` references.

3. **Write `test_karox_oracle.py`: 1–3 behaviour tests + 1 control test.**
   - **Behaviour tests (1–3):**
     - Test through the **public API only**; never assert on private helpers, internal attributes, or internal object/tree layouts unless explicitly named in the task.
     - Keep distinguishing inputs from task examples verbatim. Use your trace to verify the real end-to-end contract (including downstream consumers or state transitions grounded in the task or HEAD code), without inventing unrequested scope or speculative generalizations.
     - **One behaviour per test:** single setup -> single action -> assertion(s). Place **no actions, interactions, calls, or secondary scenarios after the expected-failing assertion** (an early failure at HEAD masks bugs in unexecuted tail lines).
     - **Prefer relational/property checks** (round-trip/idempotence, invariants, before/after state, acceptance vs. rejection, exception vs. success) over exact string/output renderings, error wording, or unstated names—unless the task explicitly states the exact output.
     - Keep tests deterministic and self-contained (no timing races, arbitrary sleeps, or external network calls).
   - **Control test (1, required):**
     - Tests an existing preserved behaviour and **passes at HEAD**.
     - Must exercise the **same fixtures, helpers, normalizers, accessors, and UI/test scaffolding** as the behaviour tests so any bug in your test code surfaces immediately at HEAD.
   - **Tag every assertion (mandatory):**
     - Put one inline comment on every assertion (`assert`, `pytest.raises`, `assertRaises`, or assertion helper):
       - `# STATED: "<verbatim quote from task>"` (copied character-for-character from the task text)
       - `# DERIVED: <path>:<line> <why>` (derived from HEAD repository code, sibling, or existing test)
     - **GUESSED is forbidden:** if an expected value, name, rendering, external-spec detail, or edge case is neither stated verbatim in the task nor established by HEAD code, omit it.

4. **Run once at HEAD and fix only test bugs.**
   - Run pytest directly on `test_karox_oracle.py` using the repository's existing environment (e.g. `pytest -rA -p no:cacheprovider <path/to/test_karox_oracle.py>`).
   - Every behaviour test must **FAIL at HEAD**—and only by an assertion on the behaviour under test or by `ImportError`/`AttributeError` for a new API explicitly named in the task.
   - The control test must **PASS at HEAD**.
   - If any test fails due to a test bug (syntax/collection error, wrong fixture, helper/normalizer bug, missing UI element, broken accessor), fix only the test and confirm. Never modify repository files, and never weaken an assertion just to make a behaviour test pass at HEAD.

Finish by replying with one line per test: `test_name | behaviour checked | PASS/FAIL at HEAD (failing line and short reason)`.

THE TASK GIVEN TO THE OTHER DEVELOPER:
You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

GFQL: extended scalar columns from bindings-row WITH not visible in subsequent non-aggregate stages

## Summary

When a multi-alias bindings-row WITH stage uses \`extend\` mode to add scalar columns (e.g., \`WITH tag, post.creationDate AS cd\`), the new columns (\`cd\`) are correctly added to the DataFrame but are not visible to subsequent non-aggregate stages (RETURN, WITH).

## Root cause

\`_build_projection_plan()\` in \`lowering.py\` resolves projected column references by prepending the active alias: \`bv\` from source \`b.val\` becomes \`a.b.val\` instead of the direct column name \`bv\`. This is correct for the single-alias path (where \`a.b.val\` is a property access) but wrong for the bindings-row path (where \`bv\` is a real DataFrame column created by \`with_(extend=True)\`).

## What works

- \`WITH tag, post.creationDate AS cd RETURN tag.name, sum(cd)\` — aggregation consumes \`cd\` directly from the table, bypassing the plan's source rewriting
- \`WITH DISTINCT tag, post RETURN tag.name, count(post)\` — no extend stage

## What fails

- \`WITH tag, post.creationDate AS cd RETURN tag.name, cd\` — \`cd\` gets rewritten to \`a.post.creationDate\` instead of direct column reference
- \`WITH tag, post.creationDate AS cd, post.id AS pid RETURN tag.name, cd, pid\` — same issue for multiple scalars
- Four-stage chain: \`WITH DISTINCT → WITH scalar → WITH agg → RETURN\` — \`tag.name\` lost after aggregation

## Affected tests (xfail in PR #1043)

- \`test_string_cypher_multi_alias_with_two_scalars_extend\`
- \`test_string_cypher_multi_alias_with_four_stage_chain\`

## Fix direction

The projected column bindings from extend stages should be treated as direct column references (like row_columns) rather than alias-qualified property references. This likely requires the plan builder to distinguish between regular projected columns and extend-created columns.

Parent: #880
