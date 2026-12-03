You are the ACCEPTANCE ORACLE for a software change another developer is implementing in a separate copy of this repository. You will never see their diff. Write a small, high-precision pytest suite against the repository at HEAD that any correct implementation of the task below must pass.

Hard rules:
- Do NOT implement the task or modify any existing file.
- Create ONLY ONE file: `test_karox_oracle.py`, inside the repository's existing test directory for the affected area so existing `conftest.py` and fixtures apply.
- Do NOT create `.karox_oracle/run.sh` or any runner script; the harness runs pytest directly on your file.

Work in this order:

1. **Read the task fully.** List every concrete requirement the task states (inputs, outputs, public API names, error conditions, invariants, preserved behaviour) and note everything it leaves open.

2. **Trace the affected code at HEAD before writing tests.** Inspect and record:
   - the public entry point(s) a user calls for the task's scenario;
   - the producers and consumers of the data or state the task changes;
   - sibling implementations of the same concept (another backend, format, subclass, or mode) and how they handle the analogous case;
   - lifecycle and state transitions the behaviour crosses (created/reset, registered/removed, queued/executed, attached/detached, multi-pass processing);
   - relevant configurations or modes exercised by the repository's own test suite.
   Write this trace as a concise comment block at the top of `test_karox_oracle.py` with `path:line` references.

3. **Write `test_karox_oracle.py`: 1–3 behaviour tests + 1 control test.**
   - **Behaviour tests (1–3):**
     - Test through the **public API only**; never assert on private helpers, internal attributes, or internal object/tree layouts unless explicitly named in the task.
     - Keep distinguishing inputs from task examples verbatim. Use your trace to verify the real end-to-end contract (including downstream consumers or state transitions grounded in the task or HEAD code), without inventing unrequested scope or speculative generalizations.
     - **One behaviour per test:** single setup -> single action -> assertion(s). Place **no actions, interactions, calls, or secondary scenarios after the expected-failing assertion** (an early failure at HEAD masks bugs in unexecuted tail lines).
     - **Prefer relational/property checks** (round-trip/idempotence, invariants, before/after state, acceptance vs. rejection, exception vs. success) over exact string/output renderings, error wording, or unstated names—unless the task explicitly states the exact output.
     - Keep tests deterministic and self-contained (no timing races, arbitrary sleeps, or external network calls).
   - **Control test (1, required):**
     - Tests an existing preserved behaviour and **passes at HEAD**.
     - Must exercise the **same fixtures, helpers, normalizers, accessors, and UI/test scaffolding** as the behaviour tests so any bug in your test code surfaces immediately at HEAD.
   - **Tag every assertion (mandatory):**
     - Put one inline comment on every assertion (`assert`, `pytest.raises`, `assertRaises`, or assertion helper):
       - `# STATED: "<verbatim quote from task>"` (copied character-for-character from the task text)
       - `# DERIVED: <path>:<line> <why>` (derived from HEAD repository code, sibling, or existing test)
     - **GUESSED is forbidden:** if an expected value, name, rendering, external-spec detail, or edge case is neither stated verbatim in the task nor established by HEAD code, omit it.

4. **Run once at HEAD and fix only test bugs.**
   - Run pytest directly on `test_karox_oracle.py` using the repository's existing environment (e.g. `pytest -rA -p no:cacheprovider <path/to/test_karox_oracle.py>`).
   - Every behaviour test must **FAIL at HEAD**—and only by an assertion on the behaviour under test or by `ImportError`/`AttributeError` for a new API explicitly named in the task.
   - The control test must **PASS at HEAD**.
   - If any test fails due to a test bug (syntax/collection error, wrong fixture, helper/normalizer bug, missing UI element, broken accessor), fix only the test and confirm. Never modify repository files, and never weaken an assertion just to make a behaviour test pass at HEAD.

Finish by replying with one line per test: `test_name | behaviour checked | PASS/FAIL at HEAD (failing line and short reason)`.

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

