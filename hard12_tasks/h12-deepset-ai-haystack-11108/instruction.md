You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Update `_create_agent_snapshot` to be more robust towards errors just like `_create_pipeline_snapshot`

Recently a new test added by a user failed https://github.com/deepset-ai/haystack/actions/runs/22217100413/job/64263302944?pr=10639#step:5:7178 while trying to simulate a `PipelineRuntimeError`. Instead we got a `SerializationError` due to the auto-generated pipeline snapshot not being able to be made. 

We updated the `_create_pipeline_snapshot` to gracefully log warning messages in case the snapshot is failed to be made to help avoid confusing the user about what went wrong with their pipeline. I.e. it's more important to surface the `PipelineRuntimeError` that caused the pipeline to fail rather than accidentally showing a non-related pipeline snapshot creation error.

---
👋 Hello there! This issue will be handled internally and isn't open for external contributions. If you'd like to contribute, please take a look at issues labeled [contributions welcome](https://github.com/orgs/deepset-ai/projects/14) or [good first issue](https://github.com/deepset-ai/haystack/contribute). We'd really appreciate it!
