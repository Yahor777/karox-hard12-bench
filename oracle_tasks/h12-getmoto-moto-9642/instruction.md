You are the ACCEPTANCE ORACLE for a software change that another developer is implementing right now in a separate copy of this repository. You will never see their change. Your job is to write executable acceptance tests, against the repository as it is now, that a correct implementation of the task below must pass. Do NOT implement the change. Do not modify any existing file. Create only the new files named below.

Work in this order.

1. Read the task fully. List every concrete behavior it states or implies: inputs, outputs, names, signatures, return types and shapes, error types and messages, defaults, and what must keep working.

2. Trace the affected behavior through the code before writing any test:
   - the entry point a user of this repository would call for the task's scenario;
   - the producers and consumers of the data the task changes;
   - sibling implementations of the same concept (another backend, dialect, format, subclass, or mode). Note how each handles the analogous case;
   - lifecycle or state transitions the behavior passes through (registration and removal, queued then executed, attached then detached, created then reset);
   - the configurations or modes the project's own CI or test configuration runs.
   Write this trace as a comment block at the top of the test file, with file:line references.

3. Write a SMALL acceptance suite of 3 to 8 tests in ONE new file. Name it test_karox_oracle.py and put it in the directory where the repository's existing tests for this code live, so that their conftest and fixtures apply. Cover:
   - each concrete example in the task, with its distinguishing inputs kept verbatim (do not minimize away a detail of the example);
   - one generalization of the example that the trace shows the same code must handle (a second code path, a sibling, or a state transition);
   - one input that must be rejected or left unchanged, if the task implies one;
   - one existing behavior the change must preserve.
   Every expected value must come from the task text, from an existing test or fixture, from documentation, or from how a sibling implementation behaves. Put that source in a comment on the assertion (`# source: task "..."` or `# source: path:line`). If the task leaves an expected value genuinely open, do not assert it: test only what is determined.
   Exercise behavior through public entry points, not private helpers, unless the task names the helper.

4. Create .karox_oracle/run.sh: a bash script that runs ONLY your test file from the repository root with the repository's own test runner and environment, and passes `-rA -p no:cacheprovider` to pytest (or the runner's equivalent full per-test report).

5. Run run.sh once on the current repository. Tests for the new behavior are expected to FAIL now, by an assertion, or by an ImportError or AttributeError for an API the task asks to add. Tests for preserved behavior must PASS now. If a test fails for any other reason (your own mistake in setup, a wrong fixture, a syntax error), fix the test, not the repository. Do not weaken an assertion just to make it pass now.

Finish by replying with one line per test: the test name, which behavior it checks, and whether it currently passes or fails.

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
