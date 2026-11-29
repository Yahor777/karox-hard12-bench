You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

`isPickledReactor` check requests

## Request # 1: Make the check more robust

A little history:

#2315 broke the `isPickledReactor` check because even though the file path was valid, the STRINGS did not match

#2331 Fixed the fact that the strings didn't match. In it, I attempted to make the check a little more robust via wrapping the file paths being compared in `os.path.realpath()`, which actually broke the check (so I reverted it). 

I think we need to consider this more thoughtfully, and make the check more robust. 

## Request # 2: Make reactor pickling more flexible

Right now the only reactors that get pickled are when `armiRun.yaml` is loaded. Many downstream tests use the same test reactor based off of but not exactly `armiRun`. So can we pickle those and potentially speed up those tests?
