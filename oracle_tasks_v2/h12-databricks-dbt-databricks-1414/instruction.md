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

bug: _cache_dbr_capabilities permanently poisons capability cache when version query fails

### Describe the bug

`_cache_dbr_capabilities` unconditionally writes to the class-level `_dbr_capabilities_cache` dict, even when `_query_dbr_version` returns `None`. Once written, the `if http_path not in cls._dbr_capabilities_cache` guard prevents any subsequent call from overwriting it. This permanently disables all capability-gated features for that `http_path` for the lifetime of the dbt process.

The `_try_cache_dbr_capabilities` method introduced in #1355 correctly guards against this with `if dbr_version is not None`, but only for the eager path in `_create_fresh_connection()`. The authoritative path in `open()` still uses the unguarded `_cache_dbr_capabilities`.

### Root cause

[`connections.py:200-209`](https://github.com/databricks/dbt-databricks/blob/main/dbt/adapters/databricks/connections.py#L200-L209):

```python
@classmethod
def _cache_dbr_capabilities(cls, creds, http_path):
    if http_path not in cls._dbr_capabilities_cache:
        is_cluster = is_cluster_http_path(http_path, creds.cluster_id)
        dbr_version = cls._query_dbr_version(creds, http_path)  # can return None

        cls._dbr_capabilities_cache[http_path] = DBRCapabilities(
            dbr_version=dbr_version,        # None written to cache
            is_sql_warehouse=not is_cluster,
        )
```

`DBRCapabilities(dbr_version=None)` makes `has_capability()` return `False` for all version-gated capabilities ([`dbr_capabilities.py:104`](https://github.com/databricks/dbt-databricks/blob/main/dbt/adapters/databricks/dbr_capabilities.py#L104)).

The check-then-write guard (`if http_path not in cls._dbr_capabilities_cache`) prevents subsequent calls from correcting the poisoned entry.

### Trigger conditions

`_query_dbr_version` returns `None` when:
1. `credentials_manager` is `None` at call time (raises `DbtRuntimeError`, caught by `except Exception: pass` at [`connections.py:195-196`](https://github.com/databricks/dbt-databricks/blob/main/dbt/adapters/databricks/connections.py#L195-L196))
2. Cluster is starting up / not yet reachable
3. Transient network error during the `SET spark.databricks.clusterUsageTags.sparkVersion` query

### Impact

All 7 capability-gated features are permanently disabled for the affected `http_path`:

| Capability | Min Version | Effect When Disabled |
|------------|-------------|----------------------|
| `ICEBERG` | 14.3 | **Hard error**: "iceberg requires DBR 14.3+" |
| `INSERT_BY_NAME` | 12.2 | Silent fallback to positional insert (risk of wrong column mapping with schema drift) |
| `REPLACE_ON` | 17.1 | Silent fallback to non-replace_on strategy |
| `COMMENT_ON_COLUMN` | 16.1 | Column comments silently skipped |
| `JSON_COLUMN_METADATA` | 16.2 | Fallback to legacy column introspection |
| `TIMESTAMPDIFF` | 10.4 | Fallback to non-timestampdiff SQL |
| `STREAMING_TABLE_JSON_METADATA` | 17.1 | Fallback to legacy metadata path |

`ICEBERG` is the most visible — it raises a hard error. Others silently degrade.

### Contributing factor: silent exception swallowing

[`connections.py:195-196`](https://github.com/databricks/dbt-databricks/blob/main/dbt/adapters/databricks/connections.py#L195-L196):

```python
except Exception:
    pass
```

This catches ALL errors in `_query_dbr_version` without any logging, making the cache poisoning invisible to users. There is no diagnostic output when the version query fails — the user only sees the downstream capability error.

### Suggested fix

Apply the same `None`-guard pattern that `_try_cache_dbr_capabilities` already uses:

```python
@classmethod
def _cache_dbr_capabilities(cls, creds, http_path):
    if http_path not in cls._dbr_capabilities_cache:
        is_cluster = is_cluster_http_path(http_path, creds.cluster_id)
        dbr_version = cls._query_dbr_version(creds, http_path)

        if dbr_version is not None:
            cls._dbr_capabilities_cache[http_path] = DBRCapabilities(
                dbr_version=dbr_version,
                is_sql_warehouse=not is_cluster,
            )
```

This allows subsequent calls (on retry or from another thread) to attempt the version query again rather than being blocked by a poisoned entry. The retry logic already exists in `open()` via `exponential_backoff`.

Additionally, adding debug-level logging to the `except Exception` block in `_query_dbr_version` would make failures diagnosable.

### Related

- #1354 — the named compute bug that exposed this code path
- #1355 — introduced `_try_cache_dbr_capabilities` with the `None` guard, but only for the eager path

### System information

Identified via code review of `connections.py` on main branch (post-#1355 merge). Affects all versions with the capability caching system.
