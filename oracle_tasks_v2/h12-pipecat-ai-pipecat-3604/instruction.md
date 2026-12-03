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

IVRNavigator results in TTS text input without correct spacing

### pipecat version

0.0.100

### Python version

3.12

### Operating System

MacOS

### Issue description


 CartesiaTTSService#1: Generating TTS [Great, thanks.And what’s the typical cost for a routine teeth cleaning?]

expected:
Great, thanks.  {SPACE} And what’s the typical cost for a routine teeth cleaning?



Pipeline:

   # Create UserIdleProcessor early so it can be used in wrapper
    user_idle_processor = create_user_idle_processor(timeout_seconds=15.0)
    
    async def handle_end_call_wrapper(params):
        """Wrapper to pass task and finalizer to handler."""
        return await handle_end_call(params, task, finalizer)
    
    async def handle_hold_call_wrapper(params):
        """Wrapper to pass task and user_idle_processor to handler."""
        return await handle_hold_call(params, task, user_idle_processor)
    
    
    # Initialize services (set log level to INFO to reduce empty frame warnings)
    from pipecat.processors.metrics.sentry import SentryMetrics
    
    # Create single metrics instance to share across all services    
    stt = DeepgramSTTService(
        api_key=os.getenv("DEEPGRAM_API_KEY"),
        metrics=SentryMetrics(),
    )
    tts = create_tts_service(session, metrics=SentryMetrics())
    llm = create_llm_service(metrics=SentryMetrics())

    # Register the end_call and hold_call functions
    llm.register_function("end_call", handle_end_call_wrapper)
    llm.register_function("hold_call", handle_hold_call_wrapper)
    
    # Import the configured prompt
    from ivr_config import IVR_PROMPT
    
    ivr_navigator = IVRNavigator(
        llm=llm,
        ivr_vad_params=IVR_VAD_PARAMS,
        ivr_prompt=IVR_PROMPT,
    )

    tools = ToolsSchema(standard_tools=[END_CALL_FUNCTION, HOLD_CALL_FUNCTION])
    context = LLMContext(tools=tools)
    
    user_aggregator, assistant_aggregator = LLMContextAggregatorPair(
        context,
        user_params=LLMUserAggregatorParams(
            user_turn_strategies=UserTurnStrategies(
                stop=[TurnAnalyzerUserTurnStopStrategy(turn_analyzer=LocalSmartTurnAnalyzerV3())]
            ),
        ),
    )

    rtvi = RTVIProcessor(config=RTVIConfig(config=[]))

    # Audio recording processor
    audio_buffer = AudioBufferProcessor(
        num_channels=1,  # Mono for smaller files
        buffer_size=160000,  # 10 second chunks at 8kHz (8000 * 2 bytes * 10 seconds)
        enable_turn_audio=False  # Use continuous recording
    )

    pipeline = Pipeline(
        [
            transport.input(),  # Transport user input
            rtvi,  # RTVI processor
            stt,  # Speech-to-text
            user_idle_processor,  # User idle detection with escalating retries
            user_aggregator,  # User responses
            ivr_navigator,  # IVR Navigator with event handling
            tts,  # TTS
            transport.output(),  # Transport bot output
            audio_buffer,  # Audio recording
            assistant_aggregator,  # Assistant spoken responses
        ]
    )

### Reproduction steps

100% repro. Big issue with Cartesia who speaks "dot" when there's a period


Pipeline:

   # Create UserIdleProcessor early so it can be used in wrapper
    user_idle_processor = create_user_idle_processor(timeout_seconds=15.0)
    
    async def handle_end_call_wrapper(params):
        """Wrapper to pass task and finalizer to handler."""
        return await handle_end_call(params, task, finalizer)
    
    async def handle_hold_call_wrapper(params):
        """Wrapper to pass task and user_idle_processor to handler."""
        return await handle_hold_call(params, task, user_idle_processor)
    
    
    # Initialize services (set log level to INFO to reduce empty frame warnings)
    from pipecat.processors.metrics.sentry import SentryMetrics
    
    # Create single metrics instance to share across all services    
    stt = DeepgramSTTService(
        api_key=os.getenv("DEEPGRAM_API_KEY"),
        metrics=SentryMetrics(),
    )
    tts = create_tts_service(session, metrics=SentryMetrics())
    llm = create_llm_service(metrics=SentryMetrics())

    # Register the end_call and hold_call functions
    llm.register_function("end_call", handle_end_call_wrapper)
    llm.register_function("hold_call", handle_hold_call_wrapper)
    
    # Import the configured prompt
    from ivr_config import IVR_PROMPT
    
    ivr_navigator = IVRNavigator(
        llm=llm,
        ivr_vad_params=IVR_VAD_PARAMS,
        ivr_prompt=IVR_PROMPT,
    )

    tools = ToolsSchema(standard_tools=[END_CALL_FUNCTION, HOLD_CALL_FUNCTION])
    context = LLMContext(tools=tools)
    
    user_aggregator, assistant_aggregator = LLMContextAggregatorPair(
        context,
        user_params=LLMUserAggregatorParams(
            user_turn_strategies=UserTurnStrategies(
                stop=[TurnAnalyzerUserTurnStopStrategy(turn_analyzer=LocalSmartTurnAnalyzerV3())]
            ),
        ),
    )

    rtvi = RTVIProcessor(config=RTVIConfig(config=[]))

    # Audio recording processor
    audio_buffer = AudioBufferProcessor(
        num_channels=1,  # Mono for smaller files
        buffer_size=160000,  # 10 second chunks at 8kHz (8000 * 2 bytes * 10 seconds)
        enable_turn_audio=False  # Use continuous recording
    )

    pipeline = Pipeline(
        [
            transport.input(),  # Transport user input
            rtvi,  # RTVI processor
            stt,  # Speech-to-text
            user_idle_processor,  # User idle detection with escalating retries
            user_aggregator,  # User responses
            ivr_navigator,  # IVR Navigator with event handling
            tts,  # TTS
            transport.output(),  # Transport bot output
            audio_buffer,  # Audio recording
            assistant_aggregator,  # Assistant spoken responses
        ]
    )

### Expected behavior

Clean formated text from LLM 

### Actual behavior

TTS speaks incorrectly. I've come to realize this may not be a TTS issue, the sentence aggregator neeeds to split sentences and add spaces

### Logs

```shell

```
