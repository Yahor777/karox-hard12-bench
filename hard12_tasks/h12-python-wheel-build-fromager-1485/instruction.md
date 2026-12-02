You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Netrc authentication for private wheel indexes broken by SessionAuth

### Description

Requests to a private wheel cache return HTTP 401 despite valid Basic authentication credentials in netrc.

The regression was introduced by commit [cae6a49fca4dcdcf53f5fd308753ee408aac2db1 — feat(auth): add URL-dispatched session auth for GitHub and GitLab](https://github.com/python-wheel-build/fromager/commit/cae6a49fca4dcdcf53f5fd308753ee408aac2db1).

Confirmed in a builder container running **Fromager 0.101.0**.

### Observed behavior

During a wheel build:

```text
WARNING banks-2.5.0: network error checking wheel cache for 2.5.0
at https://packages.redhat.com/lightwell/python/validated/simple/:
401 Client Error: Unauthorized for url:
https://packages.redhat.com/lightwell/python/validated/simple/banks/
```

The builder generates a netrc file and passes its path through `NETRC`. The same credentials successfully authenticate using a standard Requests session.

### Minimal reproduction

Provide valid credentials for a private index through either `~/.netrc` or a file referenced by `NETRC`:

```text
machine packages.redhat.com login YOUR_USERNAME password YOUR_PASSWORD
```

Set file permissions to `0600`, then run this in an environment with Fromager installed:

```bash
NETRC=/path/to/private.netrc python - <<'PYTHON'
import requests
from fromager.request_session import session

url = (
    "https://packages.redhat.com/"
    "lightwell/python/validated/simple/banks/"
)

for name, client in [
    ("requests", requests.Session()),
    ("fromager", session),
]:
    response = client.get(url, timeout=30, allow_redirects=False)
    print(
        name,
        response.status_code,
        "auth sent:",
        "Authorization" in response.request.headers,
    )
    response.close()
PYTHON
```

Observed output:

```text
requests 200 auth sent: True
fromager 401 auth sent: False
```

This requires access to the private index; another index requiring netrc Basic authentication can be substituted.

### Cause

The commit installs a custom authentication handler:

```python
s.auth = auth
```

Requests performs its automatic netrc lookup only when neither request-specific nor session authentication is configured:

```python
if self.trust_env and not auth and not self.auth:
    auth = get_netrc_auth(url)
```

Setting `session.auth` therefore suppresses automatic netrc lookup. `SessionAuth` handles registered GitHub/GitLab hosts, but supplies no authentication for unregistered hosts such as the private wheel server.


### Expected behavior and proposed fix

For hosts without a registered authentication callback, use matching netrc credentials as HTTP Basic authentication.

A proposed fix is available in [PR #1461](https://github.com/python-wheel-build/fromager/pull/1461), with regression coverage for both netrc locations, host matching, GitHub/GitLab authentication, and explicit credentials.

