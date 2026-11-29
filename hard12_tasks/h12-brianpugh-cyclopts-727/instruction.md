You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

List of pydantic models accepts fields that would be rejected for single parameter

The following script runs fine
```python
from dataclasses import dataclass
from typing import Annotated

import cyclopts


@dataclass
class DatabaseConfig:
    host: str
    port: int


app = cyclopts.App()


@app.default
def main(
    database_config: Annotated[
        list[DatabaseConfig], cyclopts.Parameter(name="database")
    ],
):
    pass


app(["--database", '{"host": "localhost", "port": "5432", "extra": "42"}'])
```

But would fails with `Unknown option: "[database][extra]".` for a single DatabaseConfig:
```diff
@@ -16,7 +16,7 @@ app = cyclopts.App()
 @app.default
 def main(
     database_configs: Annotated[
-        list[DatabaseConfig], cyclopts.Parameter(name="database")
+        DatabaseConfig, cyclopts.Parameter(name="database")
     ],
 ):
    pass
```
I was expecting the same validation for list and single parameter.
