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
