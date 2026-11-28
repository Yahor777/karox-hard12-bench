You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Missing tool handlers can leave tool-call state hanging

## Problem
If the model calls a tool that is not registered, Pipecat logs a warning and skips it.

That sounds harmless, but by that point Pipecat may already have told other parts of the system that a tool call started.

So the tool call can start without ever getting a matching finish/error result.

## Example
The model calls `lookup_customer`, but no handler was registered.

Current behavior:
- Pipecat logs that the tool is not registered
- no terminal tool result is sent
- parts of the system can stay stuck as if a tool is still running
- the turn can go silent

Expected behavior:
- Pipecat should fail the tool call cleanly
- it should emit a normal final tool result, for example:
  - `Error: function 'lookup_customer' is not registered.`
- downstream state should be able to clean up normally
- the model should be able to continue the conversation

## Why this matters
The main issue is lifecycle consistency.

If Pipecat starts a tool call, it should always end it with a normal terminal event.

