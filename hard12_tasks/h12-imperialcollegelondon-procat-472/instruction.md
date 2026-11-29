You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Add a project creation view

Using the generic [CreateView](https://docs.djangoproject.com/en/5.1/ref/class-based-views/generic-editing/#createview) in Django.

An appropriate template will need to be included. Probably a generic one that we can re-use in other create views is good enough. 

Access to this view should be restricted to the Head of RSEs. A button at the top of the Project list should be included to create new projects.
