You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[feature] Support --verify-ssl False / `--insecure` for `conan config install-pkg`

### What is your suggestion?

Hi,

I want the `conan config install-pkg` to support disabling ssl verification to allow bootstrapping a conan config with that command.

I'm in the process of migrating from Conan 1 to Conan 2 (I know, it's late...) and while researching the target state for our eco system, I found the `conan config install-pkg` command.

I'd really like to use configuration packages to be able to version and layer different conan configuations. However for the base configuration, which contains `global.conf` and our corporate certificate I run into a chicken and egg situation. I cannot install the package due to TLS verification failure. The proper certificates are installed into the system cert stores, however it seems that Conan (or `requests` specifically) does not use them. I also tried installing `truststore` but the issue persists.

As a workaround, I tried to run `conan config install-pkg` without ssl verification - this did not work. After looking at the code, the remotes are created like this:
```python
Remote(name, url=args.url)
```

For our use-case, it would be best, if both modes (reference and path to `conanconfig.yml`) supported that setting. We have around 100 github repositories that each have their CI that runs in unconfigured (by design) docker containers. I know, that setting `REQUESTS_CA_BUNDLE` would solve this, however this feels like a hack to me.

Does that sound like a useful feature? Otherwise, if this is the wrong approach, please direct me to the best practices, how to bootstrap a conan configuration in Conan 2.

### Have you read the CONTRIBUTING guide?

- [x] I've read the CONTRIBUTING guide
