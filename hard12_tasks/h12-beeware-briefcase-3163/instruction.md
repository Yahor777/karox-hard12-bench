You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Default Android emulator skin is too high-resolution

### Describe the bug

As reported at https://github.com/beeware/toga/issues/2251, the emulator skin is apparently not "entirely cosmetic" as the Briefcase source code says, because it can change the device resolution and change the result of some tests.

### How to reproduce the bug

* Delete the emulator files at `~/.android/avd/beePhone-31.*`
* Run `briefcase run android` in any project, and let it recreate the emulator with default settings

### Screenshots

Here's the current auto-created emulator:

<img width="480" height="893" alt="Image" src="https://github.com/user-attachments/assets/a88d2340-225d-4875-87db-91f380e7de37" />

Everything is disproportionately small, the top left corner is badly cropped, and the lack of a title bar makes it difficult to move the window around.

Here it is with no skin, as used in CI:

<img width="465" height="759" alt="Image" src="https://github.com/user-attachments/assets/93e9d79e-9bdd-4946-a24e-6a75474fe0f7" />

This looks better to me in every way, so I suggest we just get rid of the skin entirely.

### Environment details

- Operating system and version: macOS
- Software versions:
  - Briefcase: main branch
