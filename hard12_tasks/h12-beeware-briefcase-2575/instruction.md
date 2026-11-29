You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

In dev/run, provide multiple app list as option, rather than an error

### What is the problem or limitation you are having?

If a project defines a single app, `briefcase dev` and `briefcase run` will start that app.

If a project defines more than one app, `briefcase dev` and `briefcase run` will raise an error. It is necessary to use `--app` to specify the app to run/dev. 

### Describe the solution you'd like

If a project has more than one app, and no app is explicitly specified, a list of options should be presented to the user to select (similar to how the list of simulators is shown to the user if no simulator is selected).

The default app should be the first one in the file.

If `--no-input` is specified, an error should be raised.

### Describe alternatives you've considered

Always run the first app, but show a warning to the user in this case.

Don't expose an "menu" option, but allow the user (or the project configuration) to specify a "default" app as a user-level option (see also #2279)


### Additional context

The implementation of this shouldn't require much more than a call to `self.console.selection_question()`, with the list of options being constructed from the list of available apps. 

The options should be a dictionary of `{app name: formal name}`.
