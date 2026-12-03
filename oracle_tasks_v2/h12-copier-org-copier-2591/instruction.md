You are the ACCEPTANCE ORACLE for a software change another developer is implementing in a separate copy of this repository. You will never see their diff. Write a small, high-precision pytest suite against the repository at HEAD that any correct implementation of the task below must pass.

Hard rules:
- Do NOT implement the task or modify any existing file.
- Create ONLY ONE file: `test_karox_oracle.py`, inside the repository's existing test directory for the affected area so existing `conftest.py` and fixtures apply.
- Do NOT create `.karox_oracle/run.sh` or any runner script; the harness runs pytest directly on your file.

Work in this order:

1. **Read the task fully.** List every concrete requirement the task states (inputs, outputs, public API names, error conditions, invariants, preserved behaviour) and note everything it leaves open.

2. **Trace the affected code at HEAD before writing tests.** Inspect and record:
   - the public entry point(s) a user calls for the task's scenario;
   - the producers and consumers of the data or state the task changes;
   - sibling implementations of the same concept (another backend, format, subclass, or mode) and how they handle the analogous case;
   - lifecycle and state transitions the behaviour crosses (created/reset, registered/removed, queued/executed, attached/detached, multi-pass processing);
   - relevant configurations or modes exercised by the repository's own test suite.
   Write this trace as a concise comment block at the top of `test_karox_oracle.py` with `path:line` references.

3. **Write `test_karox_oracle.py`: 1–3 behaviour tests + 1 control test.**
   - **Behaviour tests (1–3):**
     - Test through the **public API only**; never assert on private helpers, internal attributes, or internal object/tree layouts unless explicitly named in the task.
     - Keep distinguishing inputs from task examples verbatim. Use your trace to verify the real end-to-end contract (including downstream consumers or state transitions grounded in the task or HEAD code), without inventing unrequested scope or speculative generalizations.
     - **One behaviour per test:** single setup -> single action -> assertion(s). Place **no actions, interactions, calls, or secondary scenarios after the expected-failing assertion** (an early failure at HEAD masks bugs in unexecuted tail lines).
     - **Prefer relational/property checks** (round-trip/idempotence, invariants, before/after state, acceptance vs. rejection, exception vs. success) over exact string/output renderings, error wording, or unstated names—unless the task explicitly states the exact output.
     - Keep tests deterministic and self-contained (no timing races, arbitrary sleeps, or external network calls).
   - **Control test (1, required):**
     - Tests an existing preserved behaviour and **passes at HEAD**.
     - Must exercise the **same fixtures, helpers, normalizers, accessors, and UI/test scaffolding** as the behaviour tests so any bug in your test code surfaces immediately at HEAD.
   - **Tag every assertion (mandatory):**
     - Put one inline comment on every assertion (`assert`, `pytest.raises`, `assertRaises`, or assertion helper):
       - `# STATED: "<verbatim quote from task>"` (copied character-for-character from the task text)
       - `# DERIVED: <path>:<line> <why>` (derived from HEAD repository code, sibling, or existing test)
     - **GUESSED is forbidden:** if an expected value, name, rendering, external-spec detail, or edge case is neither stated verbatim in the task nor established by HEAD code, omit it.

4. **Run once at HEAD and fix only test bugs.**
   - Run pytest directly on `test_karox_oracle.py` using the repository's existing environment (e.g. `pytest -rA -p no:cacheprovider <path/to/test_karox_oracle.py>`).
   - Every behaviour test must **FAIL at HEAD**—and only by an assertion on the behaviour under test or by `ImportError`/`AttributeError` for a new API explicitly named in the task.
   - The control test must **PASS at HEAD**.
   - If any test fails due to a test bug (syntax/collection error, wrong fixture, helper/normalizer bug, missing UI element, broken accessor), fix only the test and confirm. Never modify repository files, and never weaken an assertion just to make a behaviour test pass at HEAD.

Finish by replying with one line per test: `test_name | behaviour checked | PASS/FAIL at HEAD (failing line and short reason)`.

THE TASK GIVEN TO THE OTHER DEVELOPER:
You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

9.14 breaks relative paths

### Describe the problem

We have a setup with template and sub-projects in the same repository.
We generate new subprojects with a script.

```
    ...

    try:
        # Find number of level up to copier.yaml
        src_path = Path(os.sep.join([".."] * len(tmp_tgt_dir.relative_to(inv.repo_dir).parents)))
        print("src_path:", src_path)
        print("")

        os.chdir(tmp_tgt_dir)
        # See https://copier.readthedocs.io/en/stable/reference/main/
        with Worker(src_path=str(src_path), vcs_ref=vcs_ref, data=copier_data_args, pretend=pretend, unsafe=True, skip_tasks=True) as worker:
            worker.run_copy()
            answers_relpath = worker.answers_relpath
            subproject = worker.subproject
    except:
        rmf(tmp_tgt_dir)
        raise

   ...
```

This ensures that each sub-project has a relative path to the template, the expected .copier-answers.yml:

```
# Changes here will be overwritten by Copier
_commit: 6.1.0
_src_path: ../../../..
...
```

With copier 9.14 `_src_path` is not handled correctly:

```
File "/home/[w91256@ccta.dk/src/devops/customer-inventory/utils/lib/inventory/project.py](http://w91256@ccta.dk/src/devops/customer-inventory/utils/lib/inventory/project.py)", line 245, in generate
    with Worker(src_path=str(src_path), vcs_ref=vcs_ref, data=copier_data_args, pretend=pretend, unsafe=True, skip_tasks=True) as worker:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_main.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_main.py)", line 279, in __exit__
    raise value
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/utils/lib/inventory/project.py](http://w91256@ccta.dk/src/devops/customer-inventory/utils/lib/inventory/project.py)", line 246, in generate
    worker.run_copy()
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_main.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_main.py)", line 101, in _wrapper
    return func(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_main.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_main.py)", line 1080, in run_copy
    self._print_message(self.template.message_before_copy)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.12/functools.py", line 998, in __get__
    val = self.func(instance)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_template.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_template.py)", line 364, in message_before_copy
    return self.config_data.get("message_before_copy", "")
           ^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.12/functools.py", line 998, in __get__
    val = self.func(instance)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_template.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_template.py)", line 304, in config_data
    result = filter_config(self._raw_config)[0]
                           ^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.12/functools.py", line 998, in __get__
    val = self.func(instance)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_template.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_template.py)", line 261, in _raw_config
    for p in self.local_abspath.glob("copier.*")
             ^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.12/functools.py", line 998, in __get__
    val = self.func(instance)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_template.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_template.py)", line 570, in local_abspath
    self.ref or get_latest_tag(self.url_expanded, self.use_prereleases),
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_vcs.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/copier/_vcs.py)", line 145, in get_latest_tag
    for tag in git("ls-remote", "--tags", "--refs", url).splitlines()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/base.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/base.py)", line 110, in __call__
    return self.run(args, **kwargs)[1]
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/base.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/base.py)", line 249, in run
    return p.run()
           ^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/base.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/base.py)", line 212, in runner
    return run_proc(p, retcode, timeout)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/processes.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/processes.py)", line 330, in run_proc
    return _check_process(proc, retcode, timeout, stdout, stderr)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/processes.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/commands/processes.py)", line 19, in _check_process
    proc.verify(retcode, timeout, stdout, stderr)
  File "/home/[w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/machines/base.py](http://w91256@ccta.dk/src/devops/customer-inventory/venv/lib64/python3.12/site-packages/plumbum/machines/base.py)", line 29, in verify
    raise ProcessExecutionError(
plumbum.commands.processes.ProcessExecutionError: Unexpected exit code: 128
Command line: | /usr/bin/git ls-remote --tags --refs ../../../..
Stderr:       | fatal: '../../../..' does not appear to be a git repository
              | fatal: Could not read from remote repository.
              |
              | Please make sure you have the correct access rights
              | and the repository exists.
``` 

We are close to 200 subprojects.
Updates are also handle automatic with the same script so that we can bulk update all projects from template changes.

### Template

Not template related

### To Reproduce

_No response_

### Logs

```console

```

### Expected behavior

Copier works with relative path to template.

### Screenshots/screencasts/logs

_No response_

### Operating system

Linux

### Operating system distribution and version

Fedora, Ubuntu, Redhat

### Copier version

9.14.0, 9.14.1

### Python version

3.12

### Installation method

uvx+pypi

### Additional context

_No response_
