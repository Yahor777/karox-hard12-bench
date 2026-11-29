You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[Possible bug] Derived dataclass does not populate help messages from base dataclass

Hi there, firstly, this is an amazing library, and there are some very good quality-of-life features that make it better than Click/Typer (also good libraries in their own rights).

With that said, I've come across some potential bugs during integration of this library in some of my project work.

This one is as the title states, help messages in base dataclasses do not correctly propagate when building CLI with a derived dataclass.

Here is a contrived example....

```python
#!/usr/bin/env python3
"""Contrived example to demonstrate nested classes missing help."""

from dataclasses import dataclass

import cyclopts


@dataclass
class BaseClass:
    """Base class."""

    some_arg: int = 42
    """Hello there."""


@dataclass
class DerivedClass(BaseClass):
    """Derived class."""

    some_other_arg: str = "The force is ok."
    """Do or do not."""


def main(params: DerivedClass) -> None:
    print(params)


if __name__ == "__main__":
    cyclopts.run(main)
```

Here is the help output....
```
Usage: nested_dataclass.py [ARGS]

╭─ Commands ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ --help -h  Display this message and exit.                                                                                                                                                                   │
│ --version  Display application version.                                                                                                                                                                     │
╰─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Parameters ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ PARAMS.SOME-ARG --params.some-arg              [default: 42]                                                                                                                                                │
│ PARAMS.SOME-OTHER-ARG --params.some-other-arg  Do or do not. [default: The force is ok.]                                                                                                                    │
╰─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```

Here I would expect "--params.some-arg" to show "Hello there." in the help.
