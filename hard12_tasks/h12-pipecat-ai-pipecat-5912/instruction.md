You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Flows: interrupting during a tts_say or function action leaves the ongoing actions count stuck

## What happens

If the user interrupts while a Flows `tts_say` or `function` action is in flight, the ongoing actions count never gets back to 0. The task awaiting `execute_actions()` hangs forever, and deferred `post_actions` never run again for the rest of the session.

## Why

`tts_say` bumps the ongoing actions count, then queues a `TTSSpeakFrame` followed by an `ActionFinishedFrame`. `function` bumps the count and queues a `FunctionActionFrame`. Those two frames are what decrement it again when they reach the downstream observer.

Both are plain `ControlFrame`s, so `FrameQueue.reset()` drops them during an interruption flush (`FrameProcessor._start_interruption` -> `reset()`). The decrement signal just disappears.

There's a second way into the same state. The `on_frame_reached_downstream` handler is registered with `sync=False`, so `BaseObject._run_handler` logs and swallows exceptions. If `frame.function` raises, the decrement on the next line is skipped and the count is stuck the same way.

## Repro

No API keys or transport needed. This uses the real `FrameQueue` and calls the real `reset()`, so nothing about the drop is simulated.

```python
"""Repro: interrupting a Flows tts_say/function action leaves the ongoing-actions count stuck."""

import asyncio
from unittest.mock import AsyncMock, Mock

from pipecat.flows.actions import ActionFinishedFrame, ActionManager, FunctionActionFrame
from pipecat.frames.frames import TTSSpeakFrame
from pipecat.utils.frame_queue import FrameQueue


def make_worker(queue: FrameQueue):
    """A stand-in worker that parks queued frames in a real pipecat FrameQueue."""
    worker = AsyncMock()
    worker.queue_frame = AsyncMock(side_effect=queue.put_nowait)
    worker.set_reached_downstream_filter = Mock()

    def event_handler(event_name):
        def decorator(func):
            setattr(worker, event_name, func)
            return func

        return decorator

    worker.event_handler = event_handler
    return worker


async def main():
    # 1. The mechanism: an interruption flush (FrameQueue.reset()) drops the frames that
    #    carry the "action finished" signal.
    async def noop(action, flow_manager):
        pass

    for frame in (ActionFinishedFrame(), FunctionActionFrame(action={}, function=noop)):
        queue = FrameQueue()
        queue.put_nowait(TTSSpeakFrame(text="Hello"))
        queue.put_nowait(frame)
        queue.reset()
        print(f"{type(frame).__name__} survives interruption flush: {not queue.empty()}")

    # 2. The consequence: execute_actions() never returns, and the ongoing actions count
    #    stays stuck for the rest of the session.
    queue = FrameQueue()
    worker = make_worker(queue)
    action_manager = ActionManager(worker, AsyncMock())

    task = asyncio.create_task(
        action_manager.execute_actions([{"type": "tts_say", "text": "Hello"}])
    )
    await asyncio.sleep(0)  # let the action queue its frames

    queue.reset()  # user interrupts

    # Deliver whatever survived the flush to the pipeline observer.
    while not queue.empty():
        await worker.on_frame_reached_downstream(worker, queue.get_nowait())

    try:
        await asyncio.wait_for(task, 1.0)
        print("execute_actions() returned; ongoing actions count:", end=" ")
    except asyncio.TimeoutError:
        task.cancel()
        print("execute_actions() HUNG; ongoing actions count:", end=" ")
    print(action_manager._ongoing_actions_count)


asyncio.run(main())
```

Current `main` prints:

```
ActionFinishedFrame survives interruption flush: False
FunctionActionFrame survives interruption flush: False
execute_actions() HUNG; ongoing actions count: 1
```

Expected is `True` / `True` / returned with a count of 0.

## Fix

Both frames want the `UninterruptibleFrame` mixin, same as `FunctionCallResultFrame` and the other completion signals that can't be lost mid-flight. The raising-handler path wants the decrement in a `finally`. PR on the way.

## Context

Originally reported and fixed against the standalone Flows repo in pipecat-ai/pipecat-flows#231 and pipecat-ai/pipecat-flows#291, which got archived before that PR could merge. `src/pipecat/flows/actions.py` is a verbatim file move, so both halves are still live here.

