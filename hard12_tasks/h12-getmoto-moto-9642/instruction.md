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
