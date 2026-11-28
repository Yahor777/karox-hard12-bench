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
