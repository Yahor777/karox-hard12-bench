You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

multi_line_output ignored when wrapping with comment

Given:
`setup.cfg`:
```ini
[isort]
atomic = True
balanced_wrapping = True
combine_as_imports = True
include_trailing_comma = True
multi_line_output = 3
order_by_type = False
float_to_top = True

extra_standard_library = typing_extensions
default_section = THIRDPARTY
sections = FUTURE,STDLIB,THIRDPARTY,FIRSTPARTY,LOCALFOLDER
```
`foo.py`:
``` python
from pythonosc.udp_client import SimpleUDPClient  # type: ignore[import-untyped]
```

Expected:
``` python
from pythonosc.udp_client import (  # type: ignore[import-untyped]
    SimpleUDPClient,
)
```

Actual:
``` python
from pythonosc.udp_client import \
    SimpleUDPClient  # type: ignore[import-untyped]
```

