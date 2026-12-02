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
