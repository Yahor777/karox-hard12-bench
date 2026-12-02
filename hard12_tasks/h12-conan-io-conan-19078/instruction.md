You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[question] Replacement API for `config.settings_yml`?

### What is your question?

We have a custom command that used `ConanAPI.config.settings_yml.possible_values()` to figure out valid values for certain settings in our settings.yml and settings_user.yml. However, it got removed in the Conan 2.21.0 API and I didn't really find a replacement. 

This works but I'm not sure it's supposed to be used externally:
```python
conan_api._api_helpers.settings_yml.possible_values()
```

Could you please tell me what's the sanctioned way to do this now?

### Have you read the CONTRIBUTING guide?

- [x] I've read the CONTRIBUTING guide
