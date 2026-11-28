You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[BUG] TestClient request mock HttpRequest's `body` attribute has the wrong type

**Describe the bug**
The [`body` attribute of the Ninja test client's mocked request object](https://github.com/vitalik/django-ninja/blob/b17dcec55efa094092a965c72511cbe2d5631884/ninja/testing/client.py#L136) has the wrong data type. The mocked object has type `str`, while a Django HttpRequest object's `body` attribute [should be a bytestring](https://docs.djangoproject.com/en/6.0/ref/request-response/#django.http.HttpRequest.body) (type `bytes`).

This leads to failures in all unit tests using the ninja client where the tested endpoint logic correctly expects the request body to be of type `bytes`, but the mocked request object incorrectly passes the type `str` - making tests fail with errors where they should not.

**Versions:**
 - Python version: 3.14 (all versions affected)
 - Django version: 6.0 (all versions affected)
 - Django-Ninja version: 1.5.3 (all versions affected)
 - Pydantic version: 2.12.5 (all versions affected)

