You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[Bug]: historyLength configuration is ignored for message/send requests

### What happened?

`MessageSendConfiguration.historyLength` value is used to restrict the number of past messages returned from the server for `message/send` requests. This value is being ignored currently and the entire history is being returned.

This works as expected for `task/get` requests.

### Relevant log output

```shell

```

### Code of Conduct

- [x] I agree to follow this project's Code of Conduct
