You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Add a reactorless test env

Started at #6952, but also needs wrappers for pytest-twisted/pytest-asyncio decorators. Depends at least on #7187

Ideally subprocess tests also should enable the reactorless mode in subprocesses (also depends on #6805, #7190 and #7186).

Steps:

1. Add a test env that only runs sync tests, skip all async tests by hijacking `@inlineCallbacks` and `@deferred_f_from_coro_f` decorators that distinguish them. #6952
2. Install `pytest-asyncio` in the no-reactor env, change the decorators to use `pytest-asyncio` code in that env and no longer skip those tests. #7233 
3. Rename decorators to more generic names. #7234 
4. After merging #7239 re-enable tests that require a HTTP download handler in the no-reactor env.
5. Add subprocess tests that use `TWISTED_ENABLED=False`.
