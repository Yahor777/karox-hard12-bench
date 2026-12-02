You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

v0.3 JSON-RPC client ignores the error body when the HTTP status is not 2xx

#1476 fixed this for `JsonRpcTransport`, but `CompatJsonRpcTransport` still raises `A2AClientError("HTTP Error: 500")` when a v0.3 server sends a JSON-RPC error with a non-2xx status. `_handle_http_error` doesn't read the body (`compat/v0_3/jsonrpc_transport.py:421`). a2a-js sends -32603 errors as HTTP 500 (#1475), and a 404 with -32001 comes back as a generic error instead of `TaskNotFoundError`.

