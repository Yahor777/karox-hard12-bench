You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

ConcurrentMultiSpanProcessor threadpool should be reset after process forked

[Environment]
---------------------
python==3.7.1
opentelemetry-api==1.7.1
opentelemetry-exporter-jaeger==1.7.1
opentelemetry-propagator-jaeger==1.7.1
opentelemetry-sdk==1.7.1

ConcurrentMultiSpanProcessor

[Issue]
-----------------
 ConcurrentMultiSpanProcessor setup thread executer to submit task for span exporter, but never reset it after process forked. This would block next span submit.

[expected behavior]
----------------------
It should be reset after process fork, like 
`
import os
os.register_at_fork(after_in_child=lambda :reset_concurrent_span_processor())
`
