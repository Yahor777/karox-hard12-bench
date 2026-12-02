You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Can't apply TailwindCSS classes forcefully in NiceGUI 3.0.0rc1

### First Check

- [x] I added a very descriptive title here.
- [x] This is not a Q&A. I am sure something is wrong with NiceGUI or its documentation.
- [x] I used the GitHub search to find a similar [issue](https://github.com/zauberzeug/nicegui/issues) and came up empty.

### Example Code

```python
from nicegui import ui

def index():
    ui.button('button').props('color="red-10"')
    # apply TailWindCSS color forcely
    ui.button('button').classes('!bg-red-700')

index()

ui.run(native=True)
```

### Description

In NiceGUI 3.0.0rc1,I can't apply TailWindCSS color forcely.
Does it works as expected?

### NiceGUI Version

3.0.0rc1

### Python Version

Python 3.12.10

### Browser

Other

### Operating System

Windows

### Additional Context

It shows this:

<img width="139" height="149" alt="Image" src="https://github.com/user-attachments/assets/3eacc703-8282-4d34-845e-6c614e8b332e" />

But in Nicegui 2.24.1, it shows this:

<img width="158" height="152" alt="Image" src="https://github.com/user-attachments/assets/0c3541b2-6576-4220-8156-5df75fd597bf" />
