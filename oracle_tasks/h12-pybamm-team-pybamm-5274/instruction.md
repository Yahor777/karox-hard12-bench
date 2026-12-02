You are the ACCEPTANCE ORACLE for a software change that another developer is implementing right now in a separate copy of this repository. You will never see their change. Your job is to write executable acceptance tests, against the repository as it is now, that a correct implementation of the task below must pass. Do NOT implement the change. Do not modify any existing file. Create only the new files named below.

Work in this order.

1. Read the task fully. List every concrete behavior it states or implies: inputs, outputs, names, signatures, return types and shapes, error types and messages, defaults, and what must keep working.

2. Trace the affected behavior through the code before writing any test:
   - the entry point a user of this repository would call for the task's scenario;
   - the producers and consumers of the data the task changes;
   - sibling implementations of the same concept (another backend, dialect, format, subclass, or mode). Note how each handles the analogous case;
   - lifecycle or state transitions the behavior passes through (registration and removal, queued then executed, attached then detached, created then reset);
   - the configurations or modes the project's own CI or test configuration runs.
   Write this trace as a comment block at the top of the test file, with file:line references.

3. Write a SMALL acceptance suite of 3 to 8 tests in ONE new file. Name it test_karox_oracle.py and put it in the directory where the repository's existing tests for this code live, so that their conftest and fixtures apply. Cover:
   - each concrete example in the task, with its distinguishing inputs kept verbatim (do not minimize away a detail of the example);
   - one generalization of the example that the trace shows the same code must handle (a second code path, a sibling, or a state transition);
   - one input that must be rejected or left unchanged, if the task implies one;
   - one existing behavior the change must preserve.
   Every expected value must come from the task text, from an existing test or fixture, from documentation, or from how a sibling implementation behaves. Put that source in a comment on the assertion (`# source: task "..."` or `# source: path:line`). If the task leaves an expected value genuinely open, do not assert it: test only what is determined.
   Exercise behavior through public entry points, not private helpers, unless the task names the helper.

4. Create .karox_oracle/run.sh: a bash script that runs ONLY your test file from the repository root with the repository's own test runner and environment, and passes `-rA -p no:cacheprovider` to pytest (or the runner's equivalent full per-test report).

5. Run run.sh once on the current repository. Tests for the new behavior are expected to FAIL now, by an assertion, or by an ImportError or AttributeError for an API the task asks to add. Tests for preserved behavior must PASS now. If a test fails for any other reason (your own mistake in setup, a wrong fixture, a syntax error), fix the test, not the repository. Do not weaken an assertion just to make it pass now.

Finish by replying with one line per test: the test name, which behavior it checks, and whether it currently passes or fails.

THE TASK GIVEN TO THE OTHER DEVELOPER:

You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[Bug]: Serialization with keyword args

### PyBaMM Version

21.10

### Python Version

3.11

### Describe the bug

If a function has (optional) keyword arguments, roundtrip serialization does not work

### Steps to Reproduce

```
import pybamm


def func_correct(x):
    return 2 * x


def func_incorrect(x, y=1):
    return 2 * x


x = 2
func_param = pybamm.FunctionParameter("func", {"x": x})

parameter_values = pybamm.ParameterValues({"func": func_correct})
print("Original with correct function: ", parameter_values.evaluate(func_param))
# 4

serialized = parameter_values.to_json()
parameter_values = pybamm.ParameterValues.from_json(serialized)
print("Deserialized with correct function: ", parameter_values.evaluate(func_param))
# 4

parameter_values = pybamm.ParameterValues({"func": func_incorrect})
print("Original with incorrect function: ", parameter_values.evaluate(func_param))
# 4

serialized = parameter_values.to_json()
parameter_values = pybamm.ParameterValues.from_json(serialized)
print("Deserialized with incorrect function: ", parameter_values.evaluate(func_param))
# fails


### Relevant log output

```shell
Original with correct function:  4.0
Deserialized with correct function:  4.0
Original with incorrect function:  4.0
Traceback (most recent call last):
  File "/Users/vsulzer/Code/PyBaMM/src/pybamm/parameters/parameter_values.py", line 680, in process_symbol
    return self._processed_symbols[symbol]
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^
KeyError: FunctionParameter(-0x53a3f9a2a9835e97, func, children=['2.0'], domains={})

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/Users/vsulzer/Code/PyBaMM/.local/serialization_bug_example.py", line 30, in <module>
    print("Deserialized with incorrect function: ", parameter_values.evaluate(func_param))
                                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/vsulzer/Code/PyBaMM/src/pybamm/parameters/parameter_values.py", line 947, in evaluate
    processed_symbol = self.process_symbol(symbol)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/vsulzer/Code/PyBaMM/src/pybamm/parameters/parameter_values.py", line 685, in process_symbol
    processed_symbol = self._process_function_parameter(symbol)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/vsulzer/Code/PyBaMM/src/pybamm/parameters/parameter_values.py", line 871, in _process_function_parameter
    inputs = {
             ^
  File "/Users/vsulzer/Code/PyBaMM/src/pybamm/parameters/parameter_values.py", line 871, in <dictcomp>
    inputs = {
             ^
ValueError: zip() argument 2 is shorter than argument 1
```
