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

[BUG] StaticCovariatesTransformer drops 'infrequent_sklearn' column for OneHotEncoder(min_frequency=...)

**Describe the bug**

`StaticCovariatesTransformer` silently drops the `{col}_infrequent_sklearn` column when the underlying `OneHotEncoder` is configured with `min_frequency` or `max_categories` (sklearn ≥ 1.1). `transform(...)` returns a short static-covariate frame, and `inverse_transform(...)` subsequently fails with

```
ValueError: Shape of the passed X data is not correct. Expected 3 columns, got 2.
```

Root cause is in `StaticCovariatesTransformer._create_category_mappings` at [`darts/dataprocessing/transformers/static_covariates_transformer.py:298-313`](https://github.com/unit8co/darts/blob/master/darts/dataprocessing/transformers/static_covariates_transformer.py#L298-L313):

```python
feature_names = transformer_cat.get_feature_names_out(cols_cat)
feat_idx = 0
for i, col in enumerate(cols_cat):
    col_map_cat_i = []
    expected_names = {
        f"{col}_{cat}" for cat in transformer_cat.categories_[i]
    }
    while (
        feat_idx < len(feature_names)
        and feature_names[feat_idx] in expected_names
    ):
        ...
```

`expected_names` is built from `transformer_cat.categories_[i]`, which contains only the full set of input categories. When `min_frequency` / `max_categories` collapse the rarely-seen categories, sklearn emits an *additional* synthetic feature called `{col}_infrequent_sklearn` that is not in `categories_`. The `while` loop therefore stops before consuming it, the feature is missing from `col_map_cat`, and the transformed output is one column short.

When `inverse_transform` runs, darts slices out the (truncated) mapping columns and passes them to `OneHotEncoder.inverse_transform`, which refuses the wrong shape and raises `ValueError`.

#3065 added the `expected_names` set to fix the `IndexError` for `drop='first' / 'if_binary'`. That fix covered category-dropping, but did not account for category-merging via `min_frequency` / `max_categories`.

**To Reproduce**

```python
import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from darts import TimeSeries
from darts.dataprocessing.transformers import StaticCovariatesTransformer

def mk(country):
    return TimeSeries.from_times_and_values(
        times=pd.date_range("2024-01-01", periods=5),
        values=np.ones((5, 1)),
        static_covariates=pd.DataFrame({"country": [country]}),
    )

series = [mk("US")] * 5 + [mk("KR")] * 2 + [mk("JP")]  # JP is infrequent

t = StaticCovariatesTransformer(
    transformer_cat=OneHotEncoder(sparse_output=False, min_frequency=2),
)
t.fit(series)
transformed = t.transform(series)
# static_covariates are ['country_KR', 'country_US']  <-- 'country_infrequent_sklearn' missing
t.inverse_transform(transformed)
# ValueError: Shape of the passed X data is not correct. Expected 3 columns, got 2.
```

**Expected behavior**

`transform` should preserve every column emitted by `transformer_cat.get_feature_names_out(...)`, and `inverse_transform` should round-trip back to the original categories (mapping the collapsed inputs to sklearn's `"infrequent_sklearn"` sentinel, per `OneHotEncoder.inverse_transform`'s own contract).

**System**
- Python: 3.12.12
- darts: master (112a81997…)
- scikit-learn: 1.8+

**Additional context**

A fix that augments `expected_names` with `{col}_infrequent_sklearn` plus parametrized regression coverage is submitted as a separate PR.
