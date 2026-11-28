You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

DeepgramSTTService Forcing HTTPS or WSS

### pipecat version

0.0.105

### Python version

3.11.5

### Operating System

MacOS 26.2

### Issue description

The new DeepgramSTTService implementation requires the base_url to be https or wss, if it is not it will prepend those protocols. When running Deepgram in an airgapped or private environment using https or wss is not necessary and adds additional overhead. So requiring https or wss is redundant and should be removed. The user should be able to pass the exact url without it being modified.

```
        if base_url:
            try:
                from deepgram import DeepgramClientEnvironment

                ws_url = base_url if base_url.startswith("wss://") else f"wss://{base_url}"
                http_url = base_url if base_url.startswith("https://") else f"https://{base_url}"
                environment = DeepgramClientEnvironment(
                    base=http_url,
                    production=ws_url,
                    agent=ws_url,
                )
                self._client = AsyncDeepgramClient(api_key=api_key, environment=environment)
```

### Reproduction steps

Create DeepgramSTTService and set the base_url argument as http:// or ws://

### Expected behavior

Allows the base_url that you pass without modification

### Actual behavior

Guarantees the URL starts with https:// or wss://

### Logs

```shell

```
