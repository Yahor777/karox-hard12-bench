You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Fail to parse missing argument of tagged union

The following script raises an uncaught `IndexError: list index out of range`, during the handling of the exception `pydantic_core._pydantic_core.ValidationError: 1 validation error for tagged-union[Cat,Dog]
cat.rainbow`:
```python
from dataclasses import dataclass
from typing import Annotated, Literal

import cyclopts
import pydantic


@dataclass
class Cat:
    rainbow: bool
    type: Literal["cat"]


@dataclass
class Dog:
    type: Literal["dog"]


@dataclass
class AnimalParameter:
    animal: Annotated[Cat | Dog, pydantic.Field(discriminator="type")]

app = cyclopts.App()


@app.default
def main(animal_parameter: Annotated[AnimalParameter, cyclopts.Parameter(name="*")]):
    pass


app(["--animal.type", "cat"])
```

I was expecting a pretty error like `Parameter "--animal.rainbow" flag required.`.
