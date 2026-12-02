You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

False downgrade when updating by SHA past a new development tag

### Describe the problem

Copier rejects an update to a descendant commit as a downgrade when a new development tag changes the inferred version ordering. Both the initial copy and the update explicitly select untagged commits by SHA.

### Template

The reproduction below creates a minimal local Git template containing `copier.yml`, an answers template, and a `message.txt` file.

### To Reproduce

Run this script with `git` and `uvx` available. It prints the path to a temporary
directory where it creates a Git template and a generated project.

The script copies the template from an untagged commit three commits past
`1.0.0.dev1`. It then creates the `1.0.0.dev2` tag on a later commit and selects
the commit immediately after that tag for the update. Both Copier commands use
explicit commit SHAs. Before running the update, the script checks that the new
SHA is a descendant of the original one.

```sh
(
    set -eu
    cd "$(mktemp -d)"
    root=$(pwd -P)
    printf 'Reproduction directory: %s\n' "$root"

    copier_repro() {
        uvx --no-config --default-index https://pypi.org/simple \
            --python 3.12.12 --from 'copier==9.19.1' copier "$@"
    }
    copier_repro --version

    export GIT_AUTHOR_NAME=Repro GIT_COMMITTER_NAME=Repro
    export GIT_AUTHOR_EMAIL=repro@example.invalid GIT_COMMITTER_EMAIL=repro@example.invalid

    git init -q template
    printf '{}\n' > template/copier.yml
    printf '{{ _copier_answers | to_nice_yaml }}\n' > template/.copier-answers.yml.jinja
    printf 'original\n' > template/message.txt
    git -C template add .
    git -C template commit -qm 'Initial template'
    git -C template tag 1.0.0.dev1

    for n in 1 2 3; do
        git -C template commit --allow-empty -qm "After dev1 ($n)"
    done
    old_sha=$(git -C template rev-parse HEAD)
    copier_repro copy --defaults --vcs-ref "$old_sha" "$root/template" "$root/project"

    git -C project init -q
    git -C project add .
    git -C project commit -qm 'Apply template'

    git -C template commit --allow-empty -qm 'Next development release'
    git -C template tag 1.0.0.dev2
    printf 'updated\n' > template/message.txt
    git -C template commit -qam 'Change the generated message'
    new_sha=$(git -C template rev-parse HEAD)

    git -C template merge-base --is-ancestor "$old_sha" "$new_sha"
    copier_repro update --defaults --vcs-ref "$new_sha" "$root/project"
)
```

### Logs

```console
This is the output of my run. The Git ancestry check succeeds silently. Copier then rejects the update as a downgrade.

Reproduction directory: /private/var/folders/q6/5jvvyn4d17s6psv1vz7qk0000000gp/T/tmp.jKF1ekl9UT
Installed 21 packages in 25ms
copier 9.19.1

Copying from template version 1.0.0.dev4+6de9b44
    create  .copier-answers.yml
    create  message.txt


You are downgrading from 1.0.0.dev4+6de9b44 to 1.0.0.dev3+b587b44. Downgrades are not supported.
```

### Expected behavior

The update succeeds and changes `project/message.txt` to `updated`.

### Screenshots/screencasts/logs

_No response_

### Operating system

macOS

### Operating system distribution and version

macOS 27.2.1

### Copier version

copier 9.19.1

### Python version

CPython 3.12.12

### Installation method

uvx+pypi

### Additional context

The failure reproduces with Dunamai 1.26.2 and 1.26.5. The script above leaves Dunamai unpinned, and `uvx` resolved 1.26.5 in my run.

The original SHA is three commits past `1.0.0.dev1`, so Dunamai infers `1.0.0.dev4+…`. The descendant SHA is one commit past `1.0.0.dev2`, so Dunamai infers `1.0.0.dev3+…`. The shorter distance from the newer tag makes the inferred version go backwards.

**Possible fix**

In `Template.version`, keep the `.devN` number from the base tag when inferring a version for an untagged commit. Put the commit distance and SHA in the PEP 440 local version suffix. The revisions would then sort in this order.

```text
1.0.0.dev1 < 1.0.0.dev1+3.g<old-sha> < 1.0.0.dev2 < 1.0.0.dev2+1.g<new-sha>
```

Putting the numeric distance first also orders successive commits after the same tag. Applying the change in `Template.version` gives the downgrade check, update detection, and versioned migrations the same ordering.

Existing projects would get the corrected ordering by upgrading Copier alone. Copier would recalculate the version from the `_commit` value already saved in their answers files.

