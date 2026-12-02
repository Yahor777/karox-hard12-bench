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

Route53: exception when trying to delete non-existent tag

Hi,

I'm using aws-sdk V3.  
When trying to delete a non existing tag from hosted zone Route32 I get this error in the console:
```... char 'd' is not expected ..```

and this error in moto:
```
    response = self.full_dispatch_request()

  File "/usr/local/lib/python3.13/site-packages/flask/app.py", line 919, in full_dispatch_request

    rv = self.handle_user_exception(e)

  File "/usr/local/lib/python3.13/site-packages/flask_cors/extension.py", line 176, in wrapped_function

    return cors_after_request(app.make_response(f(*args, **kwargs)))

                                                ~^^^^^^^^^^^^^^^^^

  File "/usr/local/lib/python3.13/site-packages/flask/app.py", line 917, in full_dispatch_request

    rv = self.dispatch_request()

  File "/usr/local/lib/python3.13/site-packages/flask/app.py", line 902, in dispatch_request

    return self.ensure_sync(self.view_functions[rule.endpoint])(**view_args)  # type: ignore[no-any-return]

           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^

  File "/moto/moto/core/utils.py", line 119, in __call__

    result = self.callback(request, request.url, dict(request.headers))

  File "/moto/moto/route53/urls.py", line 13, in tag_response

    return Route53().list_or_change_tags_for_resource_request(

    

  File "/moto/moto/route53/responses.py", line 379, in list_or_change_tags_for_resource_request

    self.backend.change_tags_for_resource(type_, id_, tags)

    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^

  File "/moto/moto/route53/models.py", line 678, in change_tags_for_resource

    del self.resource_tags[resource_id][tags["Key"]]

        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^

KeyError: 'initial-tag-key'

172.18.0.1 - - [04/Dec/2025 16:56:49] "POST /2013-04-01/tags/hostedzone/4Q2YKW7QKK518MMA0HQY47 HTTP/1.1" 500 -

Error on request:

Traceback (most recent call last):

  File "/usr/local/lib/python3.13/site-packages/werkzeug/serving.py", line 370, in run_wsgi

    execute(self.server.app)

    ~~~~~~~^^^^^^^^^^^^^^^^^

  File "/usr/local/lib/python3.13/site-packages/werkzeug/serving.py", line 331, in execute

    application_iter = app(environ, start_response)

  File "/moto/moto/moto_server/werkzeug_app.py", line 267, in __call__

    return backend_app(environ, start_response)

  File "/usr/local/lib/python3.13/site-packages/flask/app.py", line 1536, in __call__

    return self.wsgi_app(environ, start_response)

           ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^

  File "/usr/local/lib/python3.13/site-packages/flask/app.py", line 1514, in wsgi_app

    response = self.handle_exception(e)

  File "/usr/local/lib/python3.13/site-packages/flask_cors/extension.py", line 176, in wrapped_function

    return cors_after_request(app.make_response(f(*args, **kwargs)))

                                                ~^^^^^^^^^^^^^^^^^

  File "/usr/local/lib/python3.13/site-packages/flask/app.py", line 1511, in wsgi_app

    response = self.full_dispatch_request()

  File "/usr/local/lib/python3.13/site-packages/flask/app.py", line 919, in full_dispatch_request

    rv = self.handle_user_exception(e)

  File "/usr/local/lib/python3.13/site-packages/flask_cors/extension.py", line 176, in wrapped_function

    return cors_after_request(app.make_response(f(*args, **kwargs)))

                                                ~^^^^^^^^^^^^^^^^^

  File "/usr/local/lib/python3.13/site-packages/flask/app.py", line 917, in full_dispatch_request

    rv = self.dispatch_request()

  File "/usr/local/lib/python3.13/site-packages/flask/app.py", line 902, in dispatch_request

    return self.ensure_sync(self.view_functions[rule.endpoint])(**view_args)  # type: ignore[no-any-return]

           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^

  File "/moto/moto/core/utils.py", line 119, in __call__

    result = self.callback(request, request.url, dict(request.headers))

  File "/moto/moto/route53/urls.py", line 13, in tag_response

    return Route53().list_or_change_tags_for_resource_request(

    

  File "/moto/moto/route53/responses.py", line 379, in list_or_change_tags_for_resource_request

    self.backend.change_tags_for_resource(type_, id_, tags)

    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^

  File "/moto/moto/route53/models.py", line 678, in change_tags_for_resource

    del self.resource_tags[resource_id][tags["Key"]]

        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^

KeyError: 'initial-tag-key'
```

When trying the same operation from aws cli:
```$ aws route53 change-tags-for-resource --resource-type hostedzone --resource-id 4Q2YKW7QKK518MMA0HQY47 --remove-tag-keys owner```

I get this error:
```An error occurred (500) when calling the ChangeTagsForResource operation (reached max retries: 2): Internal Server Error```
