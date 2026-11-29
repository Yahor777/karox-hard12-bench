You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Improve validation errors

### Summary

Pydantic validation errors are cryptic and overwhelming, especially when (malformed) arrays are involved. We should do our best to capture the most common failure modes and raise informative errors.

### Why is this needed?

One of the most common sources of friction when using and building Tesseracts.

### Usage example

Ugly:

```bash
$ tesseract run vectoradd apply '{"inputs": {"a": [1, 2, 3], "b": [2, 3, 3, "a"]}}'
 [-] Error running Tesseract.

Usage: tesseract run vectoradd apply [OPTIONS] PAYLOAD
Try 'tesseract run vectoradd apply -h' for help.
╭─ Error ──────────────────────────────────────────────────────────────────────╮
│ Invalid value for ApplyInputSchema: 2 validation errors for ApplyInputSchema │
│ inputs.b.`chain[EncodedArrayModel__any__float32__DIFFERENTIABLE,function-pla │
│ in[functools.partial(<function decode_array at 0xffff7b2bb2e0>,              │
│ expected_shape=(None,), expected_dtype='float32')()]]`                       │
│   Input should be a valid dictionary or instance of                          │
│ EncodedArrayModel__any__float32__DIFFERENTIABLE [type=model_type,            │
│ input_value=[2, 3, 3, 'a'], input_type=list]                                 │
│     For further information visit                                            │
│ https://errors.pydantic.dev/2.11/v/model_type                                │
│ inputs.b.`function-plain[functools.partial(<function python_to_array at      │
│ 0xffff7b2bb240>, expected_shape=(None,), expected_dtype='float32')()]`       │
│   Value error, Could not convert object to numeric NumPy array (got dtype:   │
│ <U21) [type=value_error, input_value=[2, 3, 3, 'a'], input_type=list]        │
│     For further information visit                                            │
│ https://errors.pydantic.dev/2.11/v/value_error                               │
╰──────────────────────────────────────────────────────────────────────────────╯
```

Less ugly:

```bash
╭─ Error ──────────────────────────────────────────────────────────────────────╮
│ Invalid value for ApplyInputSchema: 1 validation error for ApplyInputSchema  │
│ inputs.b                                                                     │
│   Value error, could not parse value as NumPy array.  │
│ [type=model_type,            │
│ input_value=[2, 3, 3, 'a'], input_type=list] |
│     For further information visit                                            │
│ https://errors.pydantic.dev/2.11/v/value_error                               │
╰──────────────────────────────────────────────────────────────────────────────╯
```
