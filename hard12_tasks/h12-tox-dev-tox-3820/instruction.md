You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

tox 4.45.0 requires chardet v6 which is affected by critical performance issues

Due to https://github.com/chardet/chardet/issues/321 we were forced to prevent installation of chardet 6 on all our projects as this caused multiple pipeline to fail due to serious perfomance impact. We have like ~10 tests which instead of taking 0.2 seconds each ended up running in ~70s each.

Once I introduced the ceiling of chardet, I didcovered that recent tox release did require it, which IMHO is far too soon as v6 was release just 6 days ago.
