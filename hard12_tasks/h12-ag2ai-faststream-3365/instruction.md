You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Bug: confluent: leftover `on_delivery` raises `InvalidStateError` on a done future

**Describe the bug**

`faststream.confluent` completes a produce by writing an `asyncio.Future` from librdkafka's `on_delivery` callback. That write is unguarded: `set_result` / `set_exception` run even when the future is already done.

If the publish waiter is cancelled (shutdown, task cancel) while the record is still in flight, or `on_delivery` fires twice, the leftover callback hits a finished future and raises `asyncio.InvalidStateError`. Produce already left the client. This is not a failed produce — that path raises `KafkaException`. The process stays up; the error is only the leftover callback.

Under uvloop the logged stack is only `uvloop.loop.Handle._run`, because the raise happens inside the scheduled callback, not in app code. Present in every 0.7.x that uses this producer, including 0.7.0 and 0.7.5.

**How to reproduce**

No Kafka required. The script drives the real `ack_callback` with a stand-in producer: start `send()`, cancel the waiter, then fire `on_delivery`.

```python
import asyncio
from unittest.mock import MagicMock, patch

from faststream._internal.logger.state import LoggerState
from faststream.confluent.helpers.client import AsyncConfluentProducer
from faststream.confluent.helpers.config import ConfluentFastConfig


class FakeProducer:
    def __init__(self, *args, **kwargs):
        self.on_delivery = None

    def produce(self, topic, **kwargs):
        self.on_delivery = kwargs["on_delivery"]

    def poll(self, timeout=None):
        return 0

    def flush(self, timeout=None):
        return 0


async def main():
    loop = asyncio.get_running_loop()
    loop.set_exception_handler(
        lambda _loop, ctx: print(ctx["message"], ctx["exception"]),
    )

    with patch("faststream.confluent.helpers.client.Producer", FakeProducer):
        producer = AsyncConfluentProducer(
            logger=LoggerState(),
            config=ConfluentFastConfig(bootstrap_servers="localhost:9092"),
        )
        try:
            task = asyncio.create_task(producer.send("t", value=b"x"))
            await asyncio.sleep(0)  # parked on await result_future
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass
            producer.producer.on_delivery(None, MagicMock(error=lambda: None))
            await asyncio.sleep(0)  # run the scheduled set_result
        finally:
            await producer.stop()


if __name__ == "__main__":
    asyncio.run(main())
```

Steps:

1. `uv run python repro.py`
2. Same race in the app: `broker.publish()` in flight, cancel the task (or shut the broker down), let the delivery report arrive after the waiter is gone.

**Expected behavior**

A late or duplicate delivery report is a no-op. The waiter is gone; the produce already happened. The callback should return without raising.

**Observed behavior**

```python
Exception in callback Future.set_result() InvalidStateError('invalid state')
```

On uvloop:

```python
Exception in callback <built-in method set_result of _asyncio.Future object>
InvalidStateError: invalid state
handle: <Handle Future.set_result>   # uvloop.loop.Handle
```

Process stays up. In-flight replies still land. Produce success counters keep climbing; there is no `success="false"`.

**Screenshots**

N/A

**Environment**

```python
Running FastStream 0.7.7 with CPython 3.13.0 on Darwin
```

Also reproduced on CPython 3.14 and with `uvloop` 0.22.1. Same callback in 0.7.0 and 0.7.5.

**Additional context**

Callback in `faststream/confluent/helpers/client.py`:

```python
def ack_callback(err, msg):
    if err:
        loop.call_soon_threadsafe(result_future.set_exception, KafkaException(err))
    else:
        loop.call_soon_threadsafe(result_future.set_result, msg)  # no done() check
```

A `if result_future.done(): return` before the write stops the `InvalidStateError`.

