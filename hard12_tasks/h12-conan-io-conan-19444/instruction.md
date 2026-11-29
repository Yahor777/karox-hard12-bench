You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[feature] Add ccp_info property for libs to expose their need to be linked as `$<LINK_LIBRARY:WHOLE_ARCHIVE,...>`

### What is your suggestion?

I have some local code as a sketch for this, but this came up in the process of adding libtorch to CCI, where we need to inject the flags manually as part of the `cpp_info` link flags - While this approach is more global (the proposed feature here only targets cmake), maybe this is something we want Conan to handle?

### Have you read the CONTRIBUTING guide?

- [ ] I've read the CONTRIBUTING guide
