You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Option to enable structured outputs with OpenAI Generators

**Is your feature request related to a problem? Please describe.**
OpenAI and many other llm providers are introducing structured outputs. See [this doc](https://platform.openai.com/docs/guides/structured-outputs/introduction)
- It will only be enabled for some models
- It uses `.parse` and not `.create` the way we use in our generators right now
- 
**Describe the solution you'd like**
It would be great if we can add support for this either here, or as an experimental feature while this is still in beta. For example, here's what I've tried to build:
```
from haystack import Pipeline
from haystack.components.builders import PromptBuilder
from haystack.components.generators import OpenAIGenerator
from pydantic import BaseModel

class DecomposedQuestions(BaseModel):
    questions: list[str]

splitter_prompt = """
You are a query engine.
You prepare queries that will be sent to a web search component.
Sometimes, these queries are very complex.
You split up complex queries into multiple queries so that you can run multiple searches to find an answer.
When you split a query, you separate the sub-queries with '//'.
If the query is simple, then keep it as it is.
###
Example 1:
Query: Did Microsoft or Google make more money last year?
Decomposed Questions: DecomposedQuestions(questions=['How much profit did Microsoft make?', 'How much profit did Google make?'])
###
Example 2:
Query: What is the capital of Germany?
Decomposed Questions: DecomposedQuestions(questions=['What is the capital of Germany?'])
###
Example 3:
Query: {{question}}
Decomposed Questions:
"""

builder = PromptBuilder(splitter_prompt)
llm = OpenAIGenerator(model="gpt-4o-mini", generation_kwargs={"response_format": DecomposedQuestions})

pipeline = Pipeline()

pipeline.add_component("prompt", builder)
pipeline.add_component("llm", llm)

pipeline.connect("prompt", "llm")
```

Or something similar.. 

currently this will result in the following error:
```
[/usr/local/lib/python3.10/dist-packages/openai/resources/chat/completions.py](https://localhost:8080/#) in validate_response_format(response_format)
   1414 def validate_response_format(response_format: object) -> None:
   1415     if inspect.isclass(response_format) and issubclass(response_format, pydantic.BaseModel):
-> 1416         raise TypeError(
   1417             "You tried to pass a `BaseModel` class to `chat.completions.create()`; You must use `beta.chat.completions.parse()` instead"
   1418         )

TypeError: You tried to pass a `BaseModel` class to `chat.completions.create()`; You must use `beta.chat.completions.parse()` instead
```

