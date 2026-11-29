You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Addition of `snapshot_callback` to `Agent` causes error when using `Agent` as a `ComponentTool`

**Describe the bug**
Bug was originally identified in the failing test for one of our tutorials here https://github.com/deepset-ai/haystack-tutorials/actions/runs/20904116190/job/60054567133 

To be clear this bug does not affect Haystack 2.22.0 but only Haystack main

Here is a small reproducible script
```python
import os
from haystack.components.agents import Agent
from haystack.components.generators.chat import OpenAIChatGenerator
from haystack.tools import ComponentTool


os.environ["OPENAI_API_KEY"] = "test"

agent = Agent(chat_generator=OpenAIChatGenerator(model="gpt-4o-mini"))

research_tool = ComponentTool(
    component=agent,
    description="Use this tool to find information on web or specifically on wikipedia",
    name="research_tool",
    outputs_to_string={"source": "last_message"},
)
```

**Error message**
which throws the error
```
Traceback (most recent call last):
  File "../haystack/multi_agent_issue.py", line 11, in <module>
    research_tool = ComponentTool(
                    ^^^^^^^^^^^^^^
  File "../haystack/haystack/tools/component_tool.py", line 167, in __init__
    tool_schema = parameters or self._create_tool_parameters_schema(component, inputs_from_state or {})
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "../haystack/haystack/tools/component_tool.py", line 342, in _create_tool_parameters_schema
    raise SchemaGenerationError(
haystack.tools.errors.SchemaGenerationError: Failed to create JSON schema for the run method of Component 'Agent'
```

Digging into the error it is caused by trying to create a JSONSchema from a Pydantic Model that contains the `SnapshotCallback` type which is `Callable[[PipelineSnapshot], str | None]`. 

Pydantic doesn't support creating a JSONSchema from a callabale type. `pydantic.errors.PydanticInvalidForJsonSchema: Cannot generate a JsonSchema for core_schema.CallableSchema`

**Expected behavior**
To be able to use `Agent` as a `ComponentTool` without any issues

**Additional context**
This was caused by the addition of `snapshot_callback` to `Agent` in this PR https://github.com/deepset-ai/haystack/pull/10312

cc @mpangrazzi 

