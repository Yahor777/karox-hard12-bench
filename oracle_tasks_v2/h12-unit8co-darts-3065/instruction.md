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

[BUG] IndexError when transforming static covariates with OneHotEncoder and parameter drop set

**Describe the bug**
When using the `StaticCovariatesTransformer` with sklearn's [ `OneHotEncoder`](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html) as the `transformer_cat` and having the drop parameter specified as `"if_binary"` or `"first"`, the `StaticCovariatesTransformer` is not aware of the dropped column. This results in an IndexError when calling `StaticCovariatesTransformer.transform()`. 

**To Reproduce**
```
import numpy as np
import pandas as pd
from darts import TimeSeries
from darts.dataprocessing.transformers import StaticCovariatesTransformer
from sklearn.preprocessing import OneHotEncoder
covs = ["a", "c", "b"] 
drop = "first"
static_covs = pd.DataFrame(data={"cat": covs})
series = TimeSeries.from_values(
    values=np.random.random((10, 3)),
    columns=["comp1", "comp2", "comp3"],
    static_covariates=static_covs,
)
transformer = StaticCovariatesTransformer(transformer_cat=OneHotEncoder(drop=drop))
series_transformed = transformer.fit_transform(series)
```

Results in the following error:

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\darts\dataprocessing\transformers\fittable_data_transformer.py", line 338, in fit_transform
    return self.fit(
           ^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\darts\dataprocessing\transformers\fittable_data_transformer.py", line 304, in transform
    return super().transform(
           ^^^^^^^^^^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\darts\dataprocessing\transformers\base_data_transformer.py", line 397, in transform
    transformed_data = _parallel_apply(
                       ^^^^^^^^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\darts\utils\utils.py", line 259, in _parallel_apply
    returned_data = Parallel(n_jobs=n_jobs)(
                    ^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\joblib\parallel.py", line 1986, in __call__
    return output if self.return_generator else list(output)
                                                ^^^^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\joblib\parallel.py", line 1914, in _get_sequential_output
    res = func(*args, **kwargs)
          ^^^^^^^^^^^^^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\darts\dataprocessing\transformers\base_data_transformer.py", line 47, in transform_wrapper
    out = transformer_method(cls, series_proc, params, *args, **kwargs)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\darts\dataprocessing\transformers\base_data_transformer.py", line 232, in _ts_transform
    return cls.ts_transform(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\darts\dataprocessing\transformers\static_covariates_transformer.py", line 357, in ts_transform      
    return StaticCovariatesTransformer._transform_static_covs(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\darts\dataprocessing\transformers\static_covariates_transformer.py", line 412, in _transform_static_covs
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\LocalData\Anaconda3-2024-02\envs\tsf_vgl_dev\Lib\site-packages\darts\dataprocessing\transformers\static_covariates_transformer.py", line 458, in _add_back_static_covs
    data[col_name] = vals_cat[:, idx_cat]
                     ~~~~~~~~^^^^^^^^^^^^
IndexError: index 2 is out of bounds for axis 1 with size 2
```

**Expected behavior**
The `StaticCovariatesTransformer` class should be aware of the number of ouptut features produced by the underlying tansformer.

**System (please complete the following information):**
 - Python version: 3.12
 - u8darts: 0.37.1 
 - scikit-learn: 1.7.1 

