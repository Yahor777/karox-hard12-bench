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
