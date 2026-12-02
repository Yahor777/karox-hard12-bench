You are the ACCEPTANCE ORACLE for a software change that another developer is implementing right now in a separate copy of this repository. You will never see their change. Your job is to write executable acceptance tests, against the repository as it is now, that a correct implementation of the task below must pass. Do NOT implement the change. Do not modify any existing file. Create only the new files named below.

Work in this order.

1. Read the task fully. List every concrete behavior it states or implies: inputs, outputs, names, signatures, return types and shapes, error types and messages, defaults, and what must keep working.

2. Trace the affected behavior through the code before writing any test:
   - the entry point a user of this repository would call for the task's scenario;
   - the producers and consumers of the data the task changes;
   - sibling implementations of the same concept (another backend, dialect, format, subclass, or mode). Note how each handles the analogous case;
   - lifecycle or state transitions the behavior passes through (registration and removal, queued then executed, attached then detached, created then reset);
   - the configurations or modes the project's own CI or test configuration runs.
   Write this trace as a comment block at the top of the test file, with file:line references.

3. Write a SMALL acceptance suite of 3 to 8 tests in ONE new file. Name it test_karox_oracle.py and put it in the directory where the repository's existing tests for this code live, so that their conftest and fixtures apply. Cover:
   - each concrete example in the task, with its distinguishing inputs kept verbatim (do not minimize away a detail of the example);
   - one generalization of the example that the trace shows the same code must handle (a second code path, a sibling, or a state transition);
   - one input that must be rejected or left unchanged, if the task implies one;
   - one existing behavior the change must preserve.
   Every expected value must come from the task text, from an existing test or fixture, from documentation, or from how a sibling implementation behaves. Put that source in a comment on the assertion (`# source: task "..."` or `# source: path:line`). If the task leaves an expected value genuinely open, do not assert it: test only what is determined.
   Exercise behavior through public entry points, not private helpers, unless the task names the helper.

4. Create .karox_oracle/run.sh: a bash script that runs ONLY your test file from the repository root with the repository's own test runner and environment, and passes `-rA -p no:cacheprovider` to pytest (or the runner's equivalent full per-test report).

5. Run run.sh once on the current repository. Tests for the new behavior are expected to FAIL now, by an assertion, or by an ImportError or AttributeError for an API the task asks to add. Tests for preserved behavior must PASS now. If a test fails for any other reason (your own mistake in setup, a wrong fixture, a syntax error), fix the test, not the repository. Do not weaken an assertion just to make it pass now.

Finish by replying with one line per test: the test name, which behavior it checks, and whether it currently passes or fails.

THE TASK GIVEN TO THE OTHER DEVELOPER:

You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

kms decrypt ignores key-id

## Summary

Once a piece of ciphertext has been created by a copy of Moto, it will then subsequently honor that ciphertext going forward, so long as the embedded key-id is available at all on the server

## Current Behavior

```sh
k_id=$(awslocal kms create-key --output text --query KeyMetadata.KeyId)
enc=$(awslocal kms encrypt --key-id $k_id --plaintext "$(echo "hello world" | base64 -w 0)" --output text --query CiphertextBlob)
awslocal kms decrypt --key-id "$(python3 -m uuid -u uuid4)" --ciphertext "$enc" --output text --query Plaintext | base64 --decode
```
emits "hello world"

## Expected Behavior

Unknown --key-id parameters should produce `botocore.exceptions.ClientError: An error occurred (AccessDeniedException) when calling the Decrypt operation`

```sh
k_id=$(awslocal kms create-key --output text --query KeyMetadata.KeyId)
enc=$(awslocal kms encrypt --key-id $k_id --plaintext "$(echo "hello world" | base64 -w 0)" --output text --query CiphertextBlob)
if awslocal kms decrypt --key-id "$(python3 -m uuid -u uuid4)" --ciphertext "$enc"; then
  echo "a random key-id should have terminated the exchange" >&2
  exit 1
fi
```

---

If my mental model is correct, there are two general approaches to fixing this experience:
- have the enforcement be opt-in
- use the original key-id as part of the ciphertext

For the opt-in, the `decrypt`and `re_encrypt` functions could compare the input key-id to the key-id that is currently embedded in the ciphertext. The hazard is that such comparison behavior would need to be retrofitted everywhere the kms backend touches the ciphertext, but would allow those who don't care about enforcement to continue to not concern themselves

In a more strict mode, one could essentially need the "password" of the original key-id to unlock the cipher text, and then the code could go back to behaving as it does now, including continuing to embed the key-id, IV, and tag to avoid having to make the change wide-ranging. It need not be industrial strength cryptography, merely not unconditionally trusting the input key-id

