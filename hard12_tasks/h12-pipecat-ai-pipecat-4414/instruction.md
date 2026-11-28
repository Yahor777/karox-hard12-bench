You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

`TTSSpeakFrame` greeting text missing from `on_assistant_turn_stopped` due to `LLMAssistantPushAggregationFrame` timing

### pipecat version

0.0.108

### Python version

3.12

### Operating System

Windows 11

### Issue description

`TTSSpeakFrame` with `append_to_context=True` (I use it for greetings) has two issues since the `LLMAssistantPushAggregationFrame` mechanism was introduced in PR #3936  (v0.0.105):

1. Frame ordering race in output transport: `LLMAssistantPushAggregationFrame` (no PTS) routes through the MediaSender's `_audio_queue`, while
word-level `TTSTextFrames` (with PTS from word timestamps) route through the `_clock_queue`. These are independent async tasks, and the push
aggregation frame can reach the assistant aggregator before the last word frames are released at their PTS time. This splits the greeting
text in the LLM context and can orphan trailing words as a race condition, which I am experiencing in production.

2. `on_assistant_turn_stopped` no longer fires for greetings: Prior to v0.0.105, greeting text accumulated in the aggregator until an
`InterruptionFrame`, `LLMFullResponseEndFrame`, or `CancelFrame` flushed it, which triggered `on_assistant_turn_stopped`. Now
`LLMAssistantPushAggregationFrame` calls `push_aggregation()` (which clears the buffer) but does not call `_trigger_assistant_turn_stopped()`.
Subsequent triggers find an empty buffer and skip the event. This may be intentional design, but it's a behavior changed — previously
`on_assistant_turn_stopped` was a reliable way to capture all assistant speech including `TTSSpeakFrame` greetings in transcripts and I was relying on that.

### Reproduction steps

1. Use any TTS service that provides word-level timestamps (e.g. ElevenLabs WebSocket)
2. Queue a `TTSSpeakFrame` with `append_to_context=True` on client connect
3. Register `on_assistant_turn_stopped` callback to collect transcript
4. Let the greeting play, speak after it finishes, then disconnect — observe transcript
5. Locally and with WebRTC I found reproducing race condition where the end of the greeting does get into transcription very hard to reproduce.

Minimal reproduction script:
```py
# settings = .... - I use Pydantic settings for my API keys.

transport_params = {
    "webrtc": lambda: TransportParams(
        audio_in_enabled=True,
        audio_out_enabled=True,
    ),
}


async def run_bot(transport: BaseTransport, runner_args: RunnerArguments):
    stt = SonioxSTTService(
        api_key=settings.services.soniox,
        sample_rate=16000,
    )

    tts = ElevenLabsTTSService(
        api_key=settings.services.elevenlabs,
        sample_rate=16000,
        auto_mode=True,
        settings=ElevenLabsTTSService.Settings(
            model="eleven_flash_v2_5", voice="INSERT_ID_HERE"
        ),
    )

    llm = OpenAILLMService(
        api_key=settings.services.openai,
        settings=OpenAILLMService.Settings(model="gpt-4.1-nano"),
    )

    context = LLMContext(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a friendly assistant. Keep responses short (1-2 sentences). "
                    "The user has already been greeted with: "
                    '"Hello, I am a helpful assistant. How may I help you today ?"'
                ),
            },
        ]
    )

    user_aggregator, assistant_aggregator = LLMContextAggregatorPair(
        context,
        user_params=LLMUserAggregatorParams(
            vad_analyzer=SileroVADAnalyzer(),
        ),
    )

    pipeline = Pipeline(
        [
            transport.input(),
            stt,
            user_aggregator,
            llm,
            tts,
            transport.output(),
            assistant_aggregator,
        ]
    )

    task = PipelineTask(
        pipeline,
        params=PipelineParams(enable_metrics=True, enable_usage_metrics=True),
        idle_timeout_secs=runner_args.pipeline_idle_timeout_secs
    )

    # -- Transcript collection (same pattern as chaseit_agents_runner.py) ------

    transcript: list[dict[str, Any]] = []

    @user_aggregator.event_handler("on_user_turn_stopped")
    async def on_user_turn_stopped(
        _agg: LLMUserAggregator, strategy, message: UserTurnStoppedMessage
    ):
        transcript.append(
            {
                "role": "user",
                "content": message.content,
                "timestamp": message.timestamp
                if message.timestamp
                else datetime.now(tz=timezone.utc).isoformat(),
            }
        )

    @assistant_aggregator.event_handler("on_assistant_turn_stopped")
    async def on_assistant_turn_stopped(
        _agg: LLMAssistantAggregator, message: AssistantTurnStoppedMessage
    ):
        transcript.append(
            {
                "role": "assistant",
                "content": message.content,
                "timestamp": message.timestamp
                if message.timestamp
                else datetime.now(tz=timezone.utc).isoformat(),
            }
        )

    # --------------------------------------------------------------------------

    @transport.event_handler("on_client_connected")
    async def on_client_connected(transport, client):
        logger.info("Client connected")
        await task.queue_frames(
            [
                TTSSpeakFrame(
                    text="Hello, I am a helpful assistant. How may I help you today ?",
                    append_to_context=True,
                ),
            ]
        )

    @transport.event_handler("on_client_disconnected")
    async def on_client_disconnected(transport, client):
        logger.info("Client disconnected")
        await task.cancel()

    runner = PipelineRunner(handle_sigint=runner_args.handle_sigint)
    await runner.run(task)

    # Print transcript after pipeline finishes
    logger.info(f"Transcript turns: {len(transcript)}")
    for i, turn in enumerate(transcript):
        logger.info(f"  [{i}] {turn['role']}: {turn['content']}")
    if transcript:
        logger.info(f"Full transcript JSON:\n{json.dumps(transcript, indent=2)}")
    else:
        logger.warning("No transcript entries collected!")


async def bot(runner_args: RunnerArguments):
    transport = await create_transport(runner_args, transport_params)
    await run_bot(transport, runner_args)


if __name__ == "__main__":
    from pipecat.runner.run import main

    main()
```

### Expected behavior

- The full greeting text appears as a single assistant message in the LLM context
- `on_assistant_turn_stopped` fires with the complete greeting text (as it did in v0.0.104 and earlier)
- The greeting appears as a distinct entry when collecting transcripts via `on_assistant_turn_stopped`

### Actual behavior

- LLM context is split: The greeting _sometimes_ is divided across two consecutive assistant messages because `LLMAssistantPushAggregationFrame` flushes before the clock queue releases the last word frames
- Transcript is empty or partial: `on_assistant_turn_stopped` either never fires (greeting fully consumed by `push_aggregation` with no event), or fires with only the orphaned tail (e.g., just "?") if the race leaves trailing words in the aggregation buffer
- The severity varies by transport: transports with sleep-based audio pacing (like Pipecat's own `FastAPIWebsocketOutputTransport`) have a
smaller race window; transports where `write_audio_frame` returns instantly (like `SmallWebRTCTransport`) have a larger window since the audio queue drains much faster than the clock queue releases words

Likely root cause for 1.: In `BaseOutputTransport._handle_frame`, frames with pts go to `handle_timed_frame` -> `_clock_queue`, while frames
without pts go to `handle_sync_frame` -> `_audio_queue`. `LLMAssistantPushAggregationFrame` is created without a PTS in [tts_service.py](https://github.com/pipecat-ai/pipecat/blob/ec574edd53db47e7673bcd440f1e39b01f495598/src/pipecat/services/tts_service.py#L772), so it takes the audio queue path and can overtake clock-timed word frames.

Possible fix for 1.: Set `pts = self._word_last_pts + 1` on `LLMAssistantPushAggregationFrame` when it's created in the `push_frame` override,
so it routes through the clock queue after all word frames.

Regarding 2.: It's unclear whether the omission of manual `TTSpeakFrame` from `on_assistant_turn_stopped` (official way to collect transcript according to docs) is intentional. If it is, it would be helpful to document this, especially given that this actually changed since 0.0.104.

### Logs

```shell
Here you can see `LLMAssistantPushAggregationFrame` being pushed before bot stops speaking. Sometimes it gets pushed early enough so that last bits of the greeting remain in aggregator until `on_assistant_turn_stopped` is triggered.

FRAME] 00000.994s TTSTextFrame#0(pts: 0:00:00.993540, text: [Hello,])
[FRAME] 00000.994s TTSTextFrame#1(pts: 0:00:01.492540, text: [I])
[FRAME] 00000.994s TTSTextFrame#2(pts: 0:00:01.632540, text: [am])
[FRAME] 00000.994s TTSTextFrame#3(pts: 0:00:01.759540, text: [a])
[FRAME] 00000.995s OutputTransportMessageUrgentFrame#5(message: {'label': 'rtvi-ai', 'type': 'metrics', 'data': {'ttfb': [{'processor': 'ElevenLabsTTSService#0', 'model': 'eleven_flash_v2_5', 'value': 0.2062976360321045}]}})
Bot started speaking
[FRAME] 00000.998s BotStartedSpeakingFrame#1
[FRAME] 00000.998s BotSpeakingFrame#0
[FRAME] 00000.998s BotSpeakingFrame#1
[FRAME] 00000.999s OutputTransportMessageUrgentFrame#6(message: {'label': 'rtvi-ai', 'type': 'bot-started-speaking'})
[FRAME] 00000.999s OutputTransportMessageUrgentFrame#7(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'Hello, I am a helpful assistant. How may I help you today ?', 'spoken': False, 'aggregated_by': <AggregationType.SENTENCE: 'sentence'>}})
[FRAME] 00000.999s OutputTransportMessageUrgentFrame#9(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'Hello,'}})
[FRAME] 00001.057s TTSTextFrame#4(pts: 0:00:01.841540, text: [helpful])
[FRAME] 00001.057s TTSTextFrame#5(pts: 0:00:02.201540, text: [assistant.])
[FRAME] 00001.057s TTSTextFrame#6(pts: 0:00:02.909540, text: [How])
[FRAME] 00001.057s TTSTextFrame#7(pts: 0:00:03.095540, text: [may])
[FRAME] 00001.057s TTSTextFrame#8(pts: 0:00:03.269540, text: [I])
[FRAME] 00001.057s TTSTextFrame#9(pts: 0:00:03.408540, text: [help])
[FRAME] 00001.057s TTSTextFrame#11(pts: 0:00:03.756540, text: [today])
[FRAME] 00001.057s TTSTextFrame#12(pts: 0:00:04.163540, text: [?])
[FRAME] 00001.233s BotSpeakingFrame#2
[FRAME] 00001.233s BotSpeakingFrame#3
[FRAME] 00001.434s BotSpeakingFrame#4
[FRAME] 00001.435s BotSpeakingFrame#5
[FRAME] 00001.493s OutputTransportMessageUrgentFrame#10(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'I', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00001.493s OutputTransportMessageUrgentFrame#11(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'I'}})
[FRAME] 00001.633s OutputTransportMessageUrgentFrame#12(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'am', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00001.633s OutputTransportMessageUrgentFrame#13(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'am'}})
[FRAME] 00001.675s BotSpeakingFrame#6
[FRAME] 00001.675s BotSpeakingFrame#7
[FRAME] 00001.760s OutputTransportMessageUrgentFrame#14(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'a', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00001.760s OutputTransportMessageUrgentFrame#15(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'a'}})
[FRAME] 00001.843s OutputTransportMessageUrgentFrame#16(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'helpful', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00001.844s OutputTransportMessageUrgentFrame#17(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'helpful'}})
[FRAME] 00001.914s BotSpeakingFrame#8
[FRAME] 00002.114s BotSpeakingFrame#10
[FRAME] 00002.204s OutputTransportMessageUrgentFrame#18(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'assistant.', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00002.204s OutputTransportMessageUrgentFrame#19(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'assistant.'}})
[FRAME] 00002.354s BotSpeakingFrame#12
[FRAME] 00002.354s BotSpeakingFrame#13
[FRAME] 00002.594s BotSpeakingFrame#14
[FRAME] 00002.594s BotSpeakingFrame#15
[FRAME] 00002.795s BotSpeakingFrame#16
[FRAME] 00002.795s BotSpeakingFrame#17
[FRAME] 00002.910s OutputTransportMessageUrgentFrame#20(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'How', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00002.910s OutputTransportMessageUrgentFrame#21(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'How'}})
[FRAME] 00003.034s BotSpeakingFrame#18
[FRAME] 00003.034s BotSpeakingFrame#19
[FRAME] 00003.096s OutputTransportMessageUrgentFrame#22(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'may', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00003.096s OutputTransportMessageUrgentFrame#23(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'may'}})
[FRAME] 00003.235s BotSpeakingFrame#20
[FRAME] 00003.235s BotSpeakingFrame#21
[FRAME] 00003.271s OutputTransportMessageUrgentFrame#24(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'I', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00003.271s OutputTransportMessageUrgentFrame#25(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'I'}})
[FRAME] 00003.409s OutputTransportMessageUrgentFrame#26(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'help', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00003.475s BotSpeakingFrame#22
[FRAME] 00003.475s BotSpeakingFrame#23
[FRAME] 00003.617s OutputTransportMessageUrgentFrame#28(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'you', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00003.714s BotSpeakingFrame#24
[FRAME] 00003.714s BotSpeakingFrame#25
[FRAME] 00003.758s OutputTransportMessageUrgentFrame#30(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': 'today', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00003.758s OutputTransportMessageUrgentFrame#31(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': 'today'}})
[FRAME] 00003.954s BotSpeakingFrame#26
[FRAME] 00003.954s BotSpeakingFrame#27
ElevenLabsTTSService#0 cleaning up TTS context 46123354-286e-463e-9619-2a779377e36a
[FRAME] 00004.057s LLMAssistantPushAggregationFrame#0
[FRAME] 00004.057s TTSStoppedFrame#0
[FRAME] 00004.058s OutputTransportMessageUrgentFrame#32(message: {'label': 'rtvi-ai', 'type': 'bot-tts-stopped'})
[FRAME] 00004.154s BotSpeakingFrame#28
[FRAME] 00004.154s BotSpeakingFrame#29
[FRAME] 00004.165s OutputTransportMessageUrgentFrame#33(message: {'label': 'rtvi-ai', 'type': 'bot-output', 'data': {'text': '?', 'spoken': True, 'aggregated_by': <AggregationType.WORD: 'word'>}})
[FRAME] 00004.165s OutputTransportMessageUrgentFrame#34(message: {'label': 'rtvi-ai', 'type': 'bot-tts-text', 'data': {'text': '?'}})
Bot stopped speaking based on TTSStoppedFrame
Bot stopped speaking
[FRAME] 00004.274s BotStoppedSpeakingFrame#0
[FRAME] 00004.274s BotStoppedSpeakingFrame#1
[FRAME] 00004.276s OutputTransportMessageUrgentFrame#35(message: {'label': 'rtvi-ai', 'type': 'bot-stopped-speaking'})
```
