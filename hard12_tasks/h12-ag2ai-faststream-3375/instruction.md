You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Bug: not uses custom dependency providers

**Describe the bug**
Custom `fast_depends.Provider` is not passed everywhere.

**How to reproduce**

MRE with errors
```python
import asyncio
from typing import Annotated, NewType

from fast_depends import Depends, Provider

from faststream import FastStream
from faststream.nats import NatsBroker

provider = Provider()
app = FastStream(NatsBroker(), provider=provider)

Dep = NewType("Dep", str)


@app.after_startup
async def hook(dep: Annotated[Dep, Depends(Dep)]) -> None:
    pass


async def main() -> None:
    with provider.scope(Dep, lambda: "mock dep"):
        await app.run()


asyncio.run(main())
```

**Expected behavior**
Expected output:
```bash
DEP: dep='mock dep'
```

**Additional context**
In `apply_types`, you need to pass the user’s `dependency_provider`.
