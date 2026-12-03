You are the ACCEPTANCE ORACLE for a software change another developer is implementing in a separate copy of this repository. You will never see their diff. Write a small, high-precision pytest suite against the repository at HEAD that any correct implementation of the task below must pass.

Hard rules:
- Do NOT implement the task or modify any existing file.
- Create ONLY ONE file: `test_karox_oracle.py`, inside the repository's existing test directory for the affected area so existing `conftest.py` and fixtures apply.
- Do NOT create `.karox_oracle/run.sh` or any runner script; the harness runs pytest directly on your file.

Work in this order:

1. **Read the task fully.** List every concrete requirement the task states (inputs, outputs, public API names, error conditions, invariants, preserved behaviour) and note everything it leaves open.

2. **Trace the affected code at HEAD before writing tests.** Inspect and record:
   - the public entry point(s) a user calls for the task's scenario;
   - the producers and consumers of the data or state the task changes;
   - sibling implementations of the same concept (another backend, format, subclass, or mode) and how they handle the analogous case;
   - lifecycle and state transitions the behaviour crosses (created/reset, registered/removed, queued/executed, attached/detached, multi-pass processing);
   - relevant configurations or modes exercised by the repository's own test suite.
   Write this trace as a concise comment block at the top of `test_karox_oracle.py` with `path:line` references.

3. **Write `test_karox_oracle.py`: 1–3 behaviour tests + 1 control test.**
   - **Behaviour tests (1–3):**
     - Test through the **public API only**; never assert on private helpers, internal attributes, or internal object/tree layouts unless explicitly named in the task.
     - Keep distinguishing inputs from task examples verbatim. Use your trace to verify the real end-to-end contract (including downstream consumers or state transitions grounded in the task or HEAD code), without inventing unrequested scope or speculative generalizations.
     - **One behaviour per test:** single setup -> single action -> assertion(s). Place **no actions, interactions, calls, or secondary scenarios after the expected-failing assertion** (an early failure at HEAD masks bugs in unexecuted tail lines).
     - **Prefer relational/property checks** (round-trip/idempotence, invariants, before/after state, acceptance vs. rejection, exception vs. success) over exact string/output renderings, error wording, or unstated names—unless the task explicitly states the exact output.
     - Keep tests deterministic and self-contained (no timing races, arbitrary sleeps, or external network calls).
   - **Control test (1, required):**
     - Tests an existing preserved behaviour and **passes at HEAD**.
     - Must exercise the **same fixtures, helpers, normalizers, accessors, and UI/test scaffolding** as the behaviour tests so any bug in your test code surfaces immediately at HEAD.
   - **Tag every assertion (mandatory):**
     - Put one inline comment on every assertion (`assert`, `pytest.raises`, `assertRaises`, or assertion helper):
       - `# STATED: "<verbatim quote from task>"` (copied character-for-character from the task text)
       - `# DERIVED: <path>:<line> <why>` (derived from HEAD repository code, sibling, or existing test)
     - **GUESSED is forbidden:** if an expected value, name, rendering, external-spec detail, or edge case is neither stated verbatim in the task nor established by HEAD code, omit it.

4. **Run once at HEAD and fix only test bugs.**
   - Run pytest directly on `test_karox_oracle.py` using the repository's existing environment (e.g. `pytest -rA -p no:cacheprovider <path/to/test_karox_oracle.py>`).
   - Every behaviour test must **FAIL at HEAD**—and only by an assertion on the behaviour under test or by `ImportError`/`AttributeError` for a new API explicitly named in the task.
   - The control test must **PASS at HEAD**.
   - If any test fails due to a test bug (syntax/collection error, wrong fixture, helper/normalizer bug, missing UI element, broken accessor), fix only the test and confirm. Never modify repository files, and never weaken an assertion just to make a behaviour test pass at HEAD.

Finish by replying with one line per test: `test_name | behaviour checked | PASS/FAIL at HEAD (failing line and short reason)`.

THE TASK GIVEN TO THE OTHER DEVELOPER:
You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

incorrect check for fifo topic

The following code snippet fails:
```python
import boto3
import json
import moto

mock_aws = moto.mock_aws()
mock_aws.start()

SNS_CLIENT = boto3.client("sns")

ML_HANDLER_SNS_NAME = "ml.fifo"
ML_TOPIC = SNS_CLIENT.create_topic(
    Name=ML_HANDLER_SNS_NAME,
    Attributes={
        "FifoTopic": str(True),
        "ContentBasedDeduplication": str(False),
        "FifoThroughputScope": "Topic"
    }
)
ML_TOPIC_ARN = ML_TOPIC["TopicArn"]

message = {
    "sample_uuid": "hui",
    "metadata": {
        "sample_id": "123456"
    },
    "key": "178500"
}

sns_resp = SNS_CLIENT.publish(
    TopicArn=ML_TOPIC_ARN,
    Message=json.dumps(message),
    MessageDeduplicationId=message["sample_uuid"],
    MessageGroupId=message["metadata"]["sample_id"]
)
print(f"sns_resp: {sns_resp}")
mock_aws.stop()
```
with the following error:
```
Traceback (most recent call last):
  File "/home/wladimir-sidorenko/Work/measurement_etl/./test_moto", line 33, in <module>
    sns_resp = SNS_CLIENT.publish(
               ^^^^^^^^^^^^^^^^^^^
  File "/home/wladimir-sidorenko/Work/measurement_etl/venv/lib/python3.11/site-packages/botocore/client.py", line 602, in _api_call
    return self._make_api_call(operation_name, kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/wladimir-sidorenko/Work/measurement_etl/venv/lib/python3.11/site-packages/botocore/context.py", line 123, in wrapper
    return func(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/wladimir-sidorenko/Work/measurement_etl/venv/lib/python3.11/site-packages/botocore/client.py", line 1078, in _make_api_call
    raise error_class(parsed_response, operation_name)
botocore.errorfactory.InvalidParameterException: An error occurred (InvalidParameter) when calling the Publish operation: Invalid parameter: MessageGroupId Reason: The request includes MessageGroupId parameter that is not valid for this topic type
```
moto version: 5.1.19
botocore version: 1.42.24
boto3 version: 1.42.24

although the creation of the  FIFO topic follows an [official example](https://docs.aws.amazon.com/sns/latest/dg/example_sns_PublishFifoTopic_section.html) (check Python tab and look for `"FifoTopic"`)

The reason for this is the the fifo check at https://github.com/getmoto/moto/blob/master/moto/sns/models.py#L764 expects the value of the `fifo_topic` attribute of the topic to be lower case, but the topic creation command uses standard string casting of booleans, which represents `True` as `"True"`.  Therefore, either the check at line [764](https://github.com/getmoto/moto/blob/master/moto/sns/models.py#L764) should apply `.lower()` to the value when comparing or the [attribute setting](https://github.com/getmoto/moto/blob/master/moto/sns/models.py#L575) during topic creation should unify all values to lower case.
