You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

S3: OPTIONS request on service root raises AssertionError in 5.2.6

In one of our packages we are getting test failures with v5.2.6 -- 5.2.5 and before works fine. See lsst/resources#166.

## Description

In moto 5.2.6, an `OPTIONS` request to the S3 service root fails inside moto with an AssertionError. With 5.2.5 it returned 200.

```python
import requests
from moto import mock_aws

with mock_aws():
    requests.options("https://s3.amazonaws.com/")

  File ".../moto/s3/responses.py", line 436, in _bucket_response
    return self.all_buckets()
  File ".../moto/s3/responses.py", line 271, in all_buckets
    return self.serialized(
  File ".../moto/core/responses.py", line 443, in serialized
    assert isinstance(action_result.result, Exception)
AssertionError
```

## Cause

`S3Response._bucket_response` sends every request with no bucket name to `all_buckets()`, whatever the HTTP method. In 5.2.6, `_get_action()` resolves the action only through the service router. `OPTIONS / ` matches no S3 operation, so the action is `None` and the assert in serialized() fails. In 5.2.5, the `querystring["Action"]` fallback picked up `ListBuckets`.

This matters for clients that send `OPTIONS `to the service root, such as to probe for WebDAV support. It happens with path-style presigned URLs, for example when the bucket name has an underscore.

Versions: moto 5.2.6, boto3/botocore 1.44.11, Python 3.14
