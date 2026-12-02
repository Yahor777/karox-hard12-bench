You are the ACCEPTANCE ORACLE for a software change that another developer is implementing right now in a separate copy of this repository. You will never see their change. Your job is to write executable acceptance tests, against the repository as it is now, that a correct implementation of the task below must pass. Do NOT implement the change. Do not modify any existing file. Create only the new files named below.

Work in this order.

1. Read the task fully. List every concrete behavior it states or implies: inputs, outputs, names, signatures, return types and shapes, error types and messages, defaults, and what must keep working.

2. Trace the affected behavior through the code before writing any test:
   - the entry point a user of this repository would call for the task's scenario;
   - the producers and consumers of the data the task changes;
   - sibling implementations of the same concept (another backend, dialect, format, subclass, or mode). Note how each handles the analogous case;
   - lifecycle or state transitions the behavior passes through (registration and removal, queued then executed, attached then detached, created then reset);
   - the configurations or modes the project's own CI or test configuration runs.
   Write this trace as a comment block at the top of the test file, with file:line references.

3. Write a SMALL acceptance suite of 3 to 8 tests in ONE new file. Name it test_karox_oracle.py and put it in the directory where the repository's existing tests for this code live, so that their conftest and fixtures apply. Cover:
   - each concrete example in the task, with its distinguishing inputs kept verbatim (do not minimize away a detail of the example);
   - one generalization of the example that the trace shows the same code must handle (a second code path, a sibling, or a state transition);
   - one input that must be rejected or left unchanged, if the task implies one;
   - one existing behavior the change must preserve.
   Every expected value must come from the task text, from an existing test or fixture, from documentation, or from how a sibling implementation behaves. Put that source in a comment on the assertion (`# source: task "..."` or `# source: path:line`). If the task leaves an expected value genuinely open, do not assert it: test only what is determined.
   Exercise behavior through public entry points, not private helpers, unless the task names the helper.

4. Create .karox_oracle/run.sh: a bash script that runs ONLY your test file from the repository root with the repository's own test runner and environment, and passes `-rA -p no:cacheprovider` to pytest (or the runner's equivalent full per-test report).

5. Run run.sh once on the current repository. Tests for the new behavior are expected to FAIL now, by an assertion, or by an ImportError or AttributeError for an API the task asks to add. Tests for preserved behavior must PASS now. If a test fails for any other reason (your own mistake in setup, a wrong fixture, a syntax error), fix the test, not the repository. Do not weaken an assertion just to make it pass now.

Finish by replying with one line per test: the test name, which behavior it checks, and whether it currently passes or fails.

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
