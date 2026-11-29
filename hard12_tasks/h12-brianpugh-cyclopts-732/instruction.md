You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Unknown parameters in config fails for user classes

The following script fails with error `Parameter [np][timeout] specified multiple times.`.

```python
from dataclasses import dataclass

import cyclopts

app = cyclopts.App(
    config=cyclopts.config.Dict(
        {"p": {"timeout": 3}, "np": {"timeout": 4}},
        allow_unknown=True,
        use_commands_as_keys=False,
    )
)


@dataclass
class ConnectionParameter:
    timeout: float


@app.default
def connect(*, p: ConnectionParameter):
    pass


app()
```

Setting `allow_unknown=False` does not change the outcome and it also fails with the same error when replacing the `dataclass` with `pydantic.BaseModel`.

I was excepting that the extra `np` key in the config to be ignored and the command to run successfully.

With the config dict `{"p": {"timeout": 3}}`, the `connect` function is successfully called with the expected parameter `p`. But, more surprisingly, with the config dict `{"p": 3, "np": {"timeout": 4}}` the function is also called with the same parameter and no error message.
