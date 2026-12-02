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

"FLOAT" alias for float numbers does not produce an error despite not being supported by BigQuery

### Search before asking

- [x] I searched the [issues](https://github.com/sqlfluff/sqlfluff/issues) and found no similar issues.


### What Happened

In the BQ dialect, the only accepted alias for float number is `FLOAT64` - https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types#floating_point_types

But linter for example will not throw any errors (but it will not run in BQ):

```sql
SELECT CAST("4.5" AS FLOAT)
```

### Expected Behaviour

The linter should mark it as a syntax issue or similar.

### Observed Behaviour

I would expect linter to fail here as it is not a valid BQ syntax. Not sure if it is a dialect parsing issue or maybe there should be a dialect-specific rule to flag. I lean more towards that BQ dialect should define more strictly allowed data types.

From code perspective, looks like BQ dialect relies on [DatatypeSegment](https://github.com/sqlfluff/sqlfluff/blob/2004faf0145f7c894bac6994a88ff0faa499aa7b/src/sqlfluff/dialects/dialect_bigquery.py#L1277) to define types which in terms relies on generic [DatatypeIdentifierSegment](https://github.com/sqlfluff/sqlfluff/blob/2004faf0145f7c894bac6994a88ff0faa499aa7b/src/sqlfluff/dialects/dialect_ansi.py#L340). I can see a few comments about more explicit and restrictive datatypes.

I would be interested in looking at how we can define stricter datatypes for BigQuery. Happy to submit MR. I would also appreciate any guidelines and resources from the core team regarding the issue. Maybe there were bigger concerns in the past to leave types for BQ open. 

Thank you.

### How to reproduce

Linter has no errors, it fails in BQ
```sql
SELECT CAST("4.5" AS FLOAT)
SELECT CAST("4.5" AS FLOAT2)  # as you can see any alias works
```

Linter has no errors, it works in BQ

```sql
SELECT CAST("4.5" AS FLOAT64)
```

### Dialect

BigQuery

### Version

sqlfluff, version 3.3.1

### Configuration

default one

### Are you willing to work on and submit a PR to address the issue?

- [x] Yes I am willing to submit a PR!

### Code of Conduct

- [x] I agree to follow this project's [Code of Conduct](https://github.com/sqlfluff/sqlfluff/blob/main/CODE_OF_CONDUCT.md)

