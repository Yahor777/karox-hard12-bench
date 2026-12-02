You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

speeding up the test suite

once again the test suite is getting too slow

see figure below for macos and linux (windows is not there because it's even worse)

<img width="1000" height="700" alt="Image" src="https://github.com/user-attachments/assets/a9682a60-0e21-4a22-94ca-b61d568d8dea" />

discussing with @man-shu some options

- [ ] speed up slow tests: I think we can gain a little on here, but not enough that it will be a viable way to do it
- [ ] pay to get some "proper" github action time to use more workers - NO
- [x] change testing strategy: 
  - [x] mark test as slow / fast, run fast test first and only run slow test if fast test fail (con: the fail fast may hide some other tests failure that will only 'appear' once the fast tests are fixed)
- [x] reduce how many tests we run per PR:
  - [x] run some things on schedule on main only
  - [x] reduce the testing matrix:
    - [x] run oldest supported python on all OS, run latest supported python on a single OS
    - [x] only run the "no plotting" tests on main 
  - [x] only run tests that are affected by a PR:
    - [x] rely on our the architecture we are starting to enforce with import-linter to sub-select the tests to run, for example: 
      - nilearn.signal only import from nilearn.typing and nilearn.exceptions, so if nilearn.signal is modified we only need to modify the tests for nilearn.signal
      - nilearn.glm does not import from nilearn.decoding, so no need to run the tests for decoding when working on GLM.
