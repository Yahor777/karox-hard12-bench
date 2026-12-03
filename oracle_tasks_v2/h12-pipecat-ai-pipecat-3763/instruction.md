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

AttributeError: type object 'dict' has no attribute 'f_lineno'

### pipecat version

0.0.100

### Python version

3.13.12

### Operating System

Unix

### Issue description

backend-1      | 2026-02-10 10:07:08.172 | DEBUG    | pipecat.services.openrouter.llm:create_client:62 - Creating OpenRouter client with api https://openrouter.ai/api/v1
backend-1      | 2026-02-10 10:07:08.258 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking Pipeline#16::Source -> FastAPIWebsocketInputTransport#8
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking FastAPIWebsocketInputTransport#8 -> RTVIProcessor#8
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking RTVIProcessor#8 -> LLMUserAggregator#8
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking LLMUserAggregator#8 -> OpenRouterLLMService#8
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking OpenRouterLLMService#8 -> GoogleTTSWithTimepointsService#8
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking GoogleTTSWithTimepointsService#8 -> FastAPIWebsocketOutputTransport#8
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking FastAPIWebsocketOutputTransport#8 -> LLMAssistantAggregator#8
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking LLMAssistantAggregator#8 -> Pipeline#16::Sink
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking PipelineTask#8::Source -> Pipeline#16
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.processors.frame_processor:link:562 - Linking Pipeline#16 -> PipelineTask#8::Sink
backend-1      | 2026-02-10 10:07:08.259 | DEBUG    | pipecat.pipeline.runner:run:71 - Runner PipelineRunner#8 started running PipelineTask#8
backend-1      | 2026-02-10 10:07:08.264 | DEBUG    | pipecat.pipeline.task:_wait_for_pipeline_start:624 - PipelineTask#8: Starting. Waiting for StartFrame#8 to reach the end of the pipeline...
backend-1      | {"message":"Pipecat Client connected","type":"app","name":"app.api.v1.endpoints.pipecat","msg":"Pipecat Client connected","args":[],"level":"INFO","levelno":20,"pathname":"/backend/app/api/v1/endpoints/pipecat.py","filename":"pipecat.py","module":"pipecat","exc_info":null,"exc_text":null,"stack_info":null,"lineno":273,"funcName":"on_client_connected","created":1770718028.2666419,"msecs":266.0,"relativeCreated":49831532.080797,"thread":272326087589920,"threadName":"MainThread","processName":"SpawnProcess-1","process":27,"taskName":"Task-20569","span_id":"0","trace_id":"0","otelTraceSampled":false,"service_name":"","timestamp":"2026-02-10T10:07:08+0000"}
backend-1      | 2026-02-10 10:07:08.266 | DEBUG    | pipecat.serializers.protobuf:deserialize:134 - ProtobufFrameSerializer: Transport message InputTransportMessageFrame#8(message: {'label': 'rtvi-ai', 'type': 'client-ready', 'data': {'version': '1.0.0', 'about': {'library': '@pipecat-ai/client-js', 'library_version': '1.5.0', 'platform_details': {'browser': 'Chrome', 'browser_version': '144.0.0.0', 'platform_type': 'desktop', 'engine': 'Blink'}, 'platform': 'macOS', 'platform_version': '10.15.7'}}, 'id': '3d425f30'})
backend-1      | 2026-02-10 10:07:08.270 | DEBUG    | pipecat.processors.frameworks.rtvi:_handle_client_ready:1677 - Received client-ready: version 1.0.0
backend-1      | 2026-02-10 10:07:08.270 | DEBUG    | pipecat.processors.frameworks.rtvi:_handle_client_ready:1684 - Client Details: library='@pipecat-ai/client-js' library_version='1.5.0' platform='macOS' platform_version='10.15.7' platform_details={'browser': 'Chrome', 'browser_version': '144.0.0.0', 'platform_type': 'desktop', 'engine': 'Blink'}
backend-1      | {"message":"Pipecat client ready.","type":"app","name":"app.api.v1.endpoints.pipecat","msg":"Pipecat client ready.","args":[],"level":"INFO","levelno":20,"pathname":"/backend/app/api/v1/endpoints/pipecat.py","filename":"pipecat.py","module":"pipecat","exc_info":null,"exc_text":null,"stack_info":null,"lineno":267,"funcName":"on_client_ready","created":1770718028.2718036,"msecs":271.0,"relativeCreated":49831537.242491,"thread":272326087589920,"threadName":"MainThread","processName":"SpawnProcess-1","process":27,"taskName":"Task-20579","span_id":"0","trace_id":"0","otelTraceSampled":false,"service_name":"","timestamp":"2026-02-10T10:07:08+0000"}
backend-1      | 2026-02-10 10:07:08.275 | DEBUG    | pipecat.pipeline.task:_wait_for_pipeline_start:627 - PipelineTask#8: StartFrame#8 reached the end of the pipeline, pipeline is now ready.
backend-1      | 2026-02-10 10:07:08.282 | DEBUG    | pipecat.services.openai.base_llm:_stream_chat_completions_universal_context:337 - OpenRouterLLMService#8: Generating chat from universal context [{'role': 'user', 'content': 'Start by greeting the user warmly and introducing yourself as a language tutor.'}]
backend-1      | {"message":"HTTP Request: POST https://openrouter.ai/api/v1/chat/completions \"HTTP/1.1 200 OK\"","type":"app","name":"httpx","msg":"HTTP Request: %s %s \"%s %d %s\"","args":["POST","https://openrouter.ai/api/v1/chat/completions","HTTP/1.1",200,"OK"],"level":"INFO","levelno":20,"pathname":"/backend/.venv/lib/python3.13/site-packages/httpx/_client.py","filename":"_client.py","module":"_client","exc_info":null,"exc_text":null,"stack_info":null,"lineno":1740,"funcName":"_send_single_request","created":1770718028.9735148,"msecs":973.0,"relativeCreated":49832238.953601,"thread":272326087589920,"threadName":"MainThread","processName":"SpawnProcess-1","process":27,"taskName":"OpenRouterLLMService#8::__process_frame_task_handler","span_id":"0","trace_id":"0","otelTraceSampled":false,"service_name":"","timestamp":"2026-02-10T10:07:08+0000"}
backend-1      | 2026-02-10 10:07:08.974 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_ttfb_metrics:131 - OpenRouterLLMService#8 TTFB: 0.6913299560546875
backend-1      | 2026-02-10 10:07:09.380 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:start_llm_usage_metrics:173 - OpenRouterLLMService#8 prompt tokens: 14, completion tokens: 68
backend-1      | Exception ignored in: <async_generator object AsyncStream._iter_events at 0xf7ad6c536f30>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | Exception ignored in: <async_generator object SSEDecoder.aiter_bytes at 0xf7ad6e2f0050>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | Exception ignored in: <async_generator object SSEDecoder._aiter_chunks at 0xf7ad6dd0b350>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | Exception ignored in: <async_generator object Response.aiter_bytes at 0xf7ad9614b250>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | Exception ignored in: <async_generator object Response.aiter_raw at 0xf7ad6c285490>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | Exception ignored in: <async_generator object BoundAsyncStream.__aiter__ at 0xf7ad6ce1dc70>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | Exception ignored in: <async_generator object AsyncResponseStream.__aiter__ at 0xf7ad6edcad50>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | Exception ignored in: <async_generator object PoolByteStream.__aiter__ at 0xf7ad6ce1c5f0>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | Exception ignored in: <async_generator object HTTP11ConnectionByteStream.__aiter__ at 0xf7ad6dd0aad0>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | Exception ignored in: <async_generator object AsyncHTTP11Connection._receive_response_body at 0xf7ad6dd0a7a0>
backend-1      | Traceback (most recent call last):
backend-1      |   File "uvloop/loop.pyx", line 3187, in uvloop.loop.Loop._asyncgen_finalizer_hook
backend-1      |   File "uvloop/loop.pyx", line 1289, in uvloop.loop.Loop.call_soon_threadsafe
backend-1      |   File "uvloop/cbhandles.pyx", line 329, in uvloop.loop.new_Handle
backend-1      |   File "uvloop/cbhandles.pyx", line 15, in uvloop.loop.Handle._set_loop
backend-1      |   File "uvloop/cbhandles.pyx", line 427, in uvloop.loop.extract_stack
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 449, in extract
backend-1      |     return klass._extract_from_extended_frame_gen(
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 476, in _extract_from_extended_frame_gen
backend-1      |     for f, (lineno, end_lineno, colno, end_colno) in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 446, in extended_frame_gen
backend-1      |     for f, lineno in frame_gen:
backend-1      |   File "/usr/local/lib/python3.13/traceback.py", line 389, in walk_stack
backend-1      |     yield f, f.f_lineno
backend-1      | AttributeError: type object 'dict' has no attribute 'f_lineno'
backend-1      | 2026-02-10 10:07:09.387 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_processing_metrics:152 - OpenRouterLLMService#8 processing time: 1.1042511463165283
backend-1      | 2026-02-10 10:07:09.394 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:start_tts_usage_metrics:191 - GoogleTTSWithTimepointsService#8 usage characters: 12
backend-1      | 2026-02-10 10:07:09.395 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_ttfb_metrics:131 - GoogleTTSWithTimepointsService#8 TTFB: 0.39017581939697266
backend-1      | 2026-02-10 10:07:09.395 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_processing_metrics:152 - GoogleTTSWithTimepointsService#8 processing time: 0.3904991149902344
backend-1      | 2026-02-10 10:07:09.401 | DEBUG    | pipecat.transports.base_output:_bot_started_speaking:608 - Bot started speaking
backend-1      | 2026-02-10 10:07:09.646 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:start_tts_usage_metrics:191 - GoogleTTSWithTimepointsService#8 usage characters: 27
backend-1      | 2026-02-10 10:07:09.647 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_ttfb_metrics:131 - GoogleTTSWithTimepointsService#8 TTFB: 0.25120973587036133
backend-1      | 2026-02-10 10:07:09.647 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_processing_metrics:152 - GoogleTTSWithTimepointsService#8 processing time: 0.25153326988220215
backend-1      | 2026-02-10 10:07:09.903 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:start_tts_usage_metrics:191 - GoogleTTSWithTimepointsService#8 usage characters: 102
backend-1      | 2026-02-10 10:07:09.904 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_ttfb_metrics:131 - GoogleTTSWithTimepointsService#8 TTFB: 0.2563037872314453
backend-1      | 2026-02-10 10:07:09.904 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_processing_metrics:152 - GoogleTTSWithTimepointsService#8 processing time: 0.257007360458374
backend-1      | 2026-02-10 10:07:10.387 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:start_tts_usage_metrics:191 - GoogleTTSWithTimepointsService#8 usage characters: 114
backend-1      | 2026-02-10 10:07:10.388 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_ttfb_metrics:131 - GoogleTTSWithTimepointsService#8 TTFB: 0.4828934669494629
backend-1      | 2026-02-10 10:07:10.388 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_processing_metrics:152 - GoogleTTSWithTimepointsService#8 processing time: 0.4837038516998291
backend-1      | 2026-02-10 10:07:10.690 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:start_tts_usage_metrics:191 - GoogleTTSWithTimepointsService#8 usage characters: 51
backend-1      | 2026-02-10 10:07:10.691 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_ttfb_metrics:131 - GoogleTTSWithTimepointsService#8 TTFB: 0.30188512802124023
backend-1      | 2026-02-10 10:07:10.691 | DEBUG    | pipecat.processors.metrics.frame_processor_metrics:stop_processing_metrics:152 - GoogleTTSWithTimepointsService#8 processing time: 0.30235958099365234

### Reproduction steps

       # Set up Pipecat pipeline
        ws_transport = FastAPIWebsocketTransport(
            websocket=websocket,
            params=FastAPIWebsocketParams(
                audio_in_enabled=True,
                audio_out_enabled=True,
                add_wav_header=False,
                # Note: VAD analyzer removed from backend - handled on frontend
                vad_enabled=False,
                serializer=ProtobufFrameSerializer(),
            ),
        )


        llm = OpenRouterLLMService(
            api_key=settings.OPENROUTER_API_KEY,
            model=settings.AUDIO_LLM_MODEL,
            system_instruction=_create_pipecat_system_prompt(session.learning_language, session.native_language),
        )

        # Set up conversation context
        context_messages = [
            {
                "role": "user",
                "content": "Start by greeting the user warmly and introducing yourself as a language tutor.",
            }
        ]

        # Add recent conversation history
        context_messages.extend(conversation_history)

        context = LLMContext(context_messages)  # pyright: ignore[reportArgumentType]
        context_aggregator = LLMContextAggregatorPair(context)

        # RTVI events for Pipecat client UI
        rtvi = RTVIProcessor(config=RTVIConfig(config=[]))

        tts = GoogleTTSWithTimepointsService(
            credentials_path=settings.GOOGLE_TTS_KEY_FILE,
            voice_id=settings.GOOGLE_TTS_VOICE_NAME,
            params=GoogleTTSWithTimepointsService.InputParams(
                language=Language(session.learning_language.value),
            )
        )

        pipeline = Pipeline(
            [
                ws_transport.input(),
                rtvi,
                context_aggregator.user(),
                llm,  # LLM
                tts,
                ws_transport.output(),
                context_aggregator.assistant(),
            ]
        )

        task = PipelineTask(
            pipeline,
            params=PipelineParams(
                enable_metrics=True,
                enable_usage_metrics=True,
            ),
            observers=[RTVIObserver(rtvi)],
        )

        @rtvi.event_handler("on_client_ready")
        async def on_client_ready(rtvi: RTVIProcessor) -> None:  # pyright: ignore[reportUnusedFunction]
            await rtvi.set_bot_ready()
            logger.info("Pipecat client ready.")
            # Kick off the conversation.
            await task.queue_frames([LLMRunFrame()])

        @ws_transport.event_handler("on_client_connected")
        async def on_client_connected(transport: FastAPIWebsocketTransport, client: FastAPIWebsocketClient) -> None:  # pyright: ignore[reportUnusedFunction]
            logger.info("Pipecat Client connected")

        @ws_transport.event_handler("on_client_disconnected")
        async def on_client_disconnected(transport: FastAPIWebsocketTransport, client: FastAPIWebsocketClient) -> None:  # pyright: ignore[reportUnusedFunction]
            logger.info("Pipecat Client disconnected")
            await task.cancel()

        runner = PipelineRunner(handle_sigint=False)

        await runner.run(task)

### Expected behavior

No exception is seen in logs

### Actual behavior

AttributeError: type object 'dict' has no attribute 'f_lineno'

### Logs

```shell

```
