You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[BUG] For optional fields using Union (type1 | type2), it raises exception.

**Describe the bug**
For optional fields using Union (type1 | type2), it raises the following issue - 
```python
class SomeSchema(Schema):
    height_px: float | None = None
    width_px: float | None = None
    height_unit: float | None = None
    width_unit: float | None = None
    unit: str | None = None
    x_axis: float | None = None
    y_axis: float | None = None
    x_axis_unit: float | None = None
    y_axis_unit: float | None = None
    axis_unit: str | None = None
```

```python
  File "/views.py", line 1940, in <module>
    @router.post("/", response={200: SomeSchema})
     ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lib/python3.13/site-packages/ninja/router.py", line 280, in decorator
    self.add_api_operation(
    ~~~~~~~~~~~~~~~~~~~~~~^
        path,
        ^^^^^
    ...<16 lines>...
        openapi_extra=openapi_extra,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/lib/python3.13/site-packages/ninja/router.py", line 347, in add_api_operation
    path_view.add_operation(
    ~~~~~~~~~~~~~~~~~~~~~~~^
        path=path,
        ^^^^^^^^^^
    ...<16 lines>...
        openapi_extra=openapi_extra,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/lib/python3.13/site-packages/ninja/operation.py", line 436, in add_operation
    operation = OperationClass(
        path,
    ...<16 lines>...
        openapi_extra=openapi_extra,
    )
  File "/lib/python3.13/site-packages/ninja/operation.py", line 90, in __init__
    self.signature = ViewSignature(self.path, self.view_func)
                     ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lib/python3.13/site-packages/ninja/signature/details.py", line 98, in __init__
    self.models: TModels = self._create_models()
                           ~~~~~~~~~~~~~~~~~~~^^
  File "/lib/python3.13/site-packages/ninja/signature/details.py", line 155, in _create_models
    flatten_map = self._args_flatten_map(args)
  File "/lib/python3.13/site-packages/ninja/signature/details.py", line 192, in _args_flatten_map
    for name, path in self._model_flatten_map(arg.annotation, arg.alias):
                      ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lib/python3.13/site-packages/ninja/signature/details.py", line 216, in _model_flatten_map
    yield from self._model_flatten_map(field.annotation, name)  # type: ignore
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lib/python3.13/site-packages/ninja/signature/details.py", line 212, in _model_flatten_map
    for attr, field in model.model_fields.items():
                       ^^^^^^^^^^^^^^^^^^
AttributeError: 'types.UnionType' object has no attribute 'model_fields'

```

 - Python version: 3.13
 - Django version: 5.2.9
 - Django-Ninja version: 1.5.1
 - Pydantic version: 2.12.5

