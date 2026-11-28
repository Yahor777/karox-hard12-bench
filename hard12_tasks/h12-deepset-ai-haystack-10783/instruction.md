You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Connecting multiple outputs to `AnswerBuilder.replies` is not possible

**Describe the bug**
When connecting multiple prompt outputs to AnswerBuilder.replies, the second connection fails with a `PipelineConnectError`, even though the receiver socket should accept multiple inputs. This appears related to `_make_socket_auto_variadic` not handling union-of-list receiver types.

**Error message**
```
Traceback (most recent call last):
  File "/Users/bogdan.kostic/Repositories/haystack/bogdan/flexible_connection.py", line 15, in <module>
    pipeline.connect("prompt_builder_2.prompt", "answer_builder.replies")
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/bogdan.kostic/Repositories/haystack/haystack/core/pipeline/base.py", line 627, in connect
    raise PipelineConnectError(msg)
haystack.core.errors.PipelineConnectError: Cannot connect 'prompt_builder_2.prompt' with 'answer_builder.replies': answer_builder.replies is already connected to ['prompt_builder_1'].
```

**Expected behavior**
`AnswerBuilder.replies` should accept multiple connections (e.g., two prompt builders) when its socket type is compatible with a list/variadic input. The second connection should succeed.

**Additional context**
The issue seems to be that [`_make_socket_auto_variadic`](https://github.com/deepset-ai/haystack/blob/8b3c63887846b506cd0d9c23607943c26c7d4bdc/haystack/core/pipeline/base.py#L951) does not handle receiver socket types that are a union of list types (e.g., `list[...] | list[...]`), so it doesn’t mark the socket as variadic and blocks the second connection.

**To Reproduce**
```python
from haystack.components.builders import PromptBuilder, AnswerBuilder
from haystack import Pipeline

prompt_builder_1 = PromptBuilder(template="prompt_1")
prompt_builder_2 = PromptBuilder(template="prompt_2")
answer_builder = AnswerBuilder()

pipeline = Pipeline()
pipeline.add_component("prompt_builder_1", prompt_builder_1)
pipeline.add_component("prompt_builder_2", prompt_builder_2)
pipeline.add_component("answer_builder", answer_builder)
pipeline.connect("prompt_builder_1.prompt", "answer_builder.replies")
pipeline.connect("prompt_builder_2.prompt", "answer_builder.replies")
```

---
👋 Hello there! This issue will be handled internally and isn't open for external contributions. If you'd like to contribute, please take a look at issues labeled [contributions welcome](https://github.com/orgs/deepset-ai/projects/14) or [good first issue](https://github.com/deepset-ai/haystack/contribute). We'd really appreciate it!

