You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Malformed profile config: DEBUG log record can include the text of the bad line

Follow-up from the review of #7842 (scope external skill roots to the request profile).

When a profile's `config.yaml` is malformed, the DEBUG-level record written while loading it uses `exc_info`. For some malformed shapes, the YAML parser's traceback in that record includes the text of the malformed line.

This happens in two places:
- `load_profile_config` on master;
- the external skill root resolver added in #7842, which follows the same pattern.

It only shows at DEBUG level, and #7842 doesn't add a new kind of output. Still, a config line can hold a value the operator wouldn't want in a log file.

**Suggested change:** in both places, log the config path and the error class without the parser traceback or snippet. Add a test that loads a malformed config at DEBUG level and asserts that the line's text is absent from the records.

