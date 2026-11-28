You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[question] _SystemPackageManagerTool reports misleading error message

### What is your question?

## Brief
If the system package manager tool (in my case, brew) is not found, the message is `System requirements: 'XXX' are missing but can't install ……`, which is not the real problem.

## What I came into
My project uses libomp so I added it to the system_requirements. Everything works fine on my dev macbook until gitlab CI builds it and keeps resulting in the above error. But I confirmed that brew and libomp is installed on the CI machine. This quite confusing at first.

The real problem is gitlab runner is using bash so cannot find brew by default. Brew only added shell env to .zprofile, so I have to create a .bashrc file to make it work.

## More investigation
If setting `tools.system.package_manager:mode=install`, the error becomes `Command 'brew 'install libomp' failed`. This is still general and doesn't reveal the root cause.

Using `-vvv` doesn't help. Only the same exception message repeats.

## Suggestions
- Provide more specific error message.
- Propagate underlying error info in ConanException.


### Have you read the CONTRIBUTING guide?

- [ ] I've read the CONTRIBUTING guide
