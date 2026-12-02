You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

AWS Lambda Layer list_layer_versions behavior is inconsistent with AWS official


in official [list_layer_versions](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/lambda/client/list_layer_versions.html), it always return latest version first (from most recent to oldest), but in moto implementation in 

[attach_version](https://github.com/getmoto/moto/blob/master/moto/awslambda/models.py#L586) method, seems like it simply just use a regular dict to insert a recrod, but the backend of the [list_layer_versions](https://github.com/getmoto/moto/blob/master/moto/awslambda/models.py#L1878) seems simply just iterate them in nature order. Since this is a in-memory test tools, we could just manually sort them in the memory and return .

Also I found another bug is that the CreatedDate field in list_layer_versions is ISO format with timezone, but moto returns ISO string WITHOUT timezone
