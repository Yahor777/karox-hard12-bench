You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[Feat]: Add async context manager support to EventQueue

### Is your feature request related to a problem? Please describe.

`EventQueue` has a sophisticated `close()` with graceful/immediate modes, child propagation, cross-version handling, and idempotency — but it doesn't support `async with`.

Server-side code that creates and consumes queues must use explicit `try/finally` or risk leaking resources if an exception occurs between creation and cleanup:

```python
queue = EventQueue()
try:
    await queue.enqueue_event(event)
    ...
finally:
    await queue.close()
```

### Describe the solution you'd like

Add `__aenter__` and `__aexit__` as concrete methods on `EventQueue`:

```python
async def __aenter__(self) -> 'EventQueue':
    return self

async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
    await self.close()
```

This enables the idiomatic pattern:

```python
async with EventQueue() as queue:
    await queue.enqueue_event(event)
    ...
# close() called automatically, even on exceptions
```

`__aexit__` delegates to `close()` with default `immediate=False` (graceful), which is the safe default — it waits for the queue to drain and propagates to children. Code that needs immediate shutdown can still call `await queue.close(immediate=True)` explicitly.

### Describe alternatives you've considered

* Do nothing: `try/finally` works but is verbose and easy to forget. The pattern is already established on the client side (`ClientTransport` #682, `BaseClient` #688, `Client` #719).
* Add an `immediate` parameter to `__aexit__`: This would require storing state set at construction time. Overcomplicates the design for a rare use case — code that needs `immediate=True` can call `close(immediate=True)` directly.

### Additional context

This follows the same pattern established across the client hierarchy:
- `ClientTransport` — #682
- `BaseClient` — #688
- `Client` — #719

### Code of Conduct

- [x] I agree to follow this project's Code of Conduct
