You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

ComponentTool should validate `inputs_from_state`, `outputs_to_state`

Currently users who are new to ComponentTool and State, might pass wrong values to `inputs_from_state` and they do not receive an error or a warning. We should raise an error if wrong values are passed to `inputs_from_state`, for example `{"documents": {"source": "documents"}}` and show the expected format to the user, for example `{"documents": "documents"}`.
Similarly, we should validate `outputs_to_state` input values.

@bilgeyucel @sjrl and I came across this issue when debugging a notebook.

```python
summarization_tool = ComponentTool(
    component=summarization_super_component,
    name="summarization_super_component",
    description="Writes a concise 200-word summary about the topic.",
    inputs_from_state={"documents": "documents"}  # correct
    # inputs_from_state={"documents": {"source": "documents"}}  # incorrect
)
```

```python
search_tool = ComponentTool(
    component=websearch,
    name="web_search",
    description="Search the web for current information on any topic",
    outputs_to_state={"documents": {"source": "documents"}}
)
```
