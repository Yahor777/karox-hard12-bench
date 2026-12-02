You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Change information presented in the recharge plot

At the moment, the information presented in the plot (the top one) is:
- Total capacity of the team as a function of time (in the past)
- Capacity actually used as a function of time.

However, after playing around a bit I've concuded that such information is not really that useful. What I think would be useful is:

- Average capacity of the team for project work as a function of time (i.e. between 0% and 100%, but typically around 60%-70%)
- Fraction of capacity actually used for **all** projects. This would be 100% if we use all of our time for project work; if we use exactly the capacity we allocate for projects, this trace should overlay the previous one.
- Fraction of capacity used for **charged** projects, not internal, like ProCAT. Would be 0% when we have no charged projects and would be equal to the previous trace when we only have charged projects.

This more easily help us identify how much of our time we have been using for projects and, in particular, those that bring funding in.


