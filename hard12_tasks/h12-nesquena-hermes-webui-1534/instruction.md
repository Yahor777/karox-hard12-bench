You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

YAML raw rendering still ignores line breaks after #1400


## Summary
After #1400 fixed the `parse failed` error for YAML/JSON code blocks, YAML rendering still appears broken: the raw YAML view does not preserve line breaks/formatting correctly.

## Current behavior
- the previous `parse failed` warning seems resolved
- YAML blocks now parse
- but the rendered raw YAML output still appears flattened / missing expected newlines

## Expected behavior
The raw YAML view should preserve the original YAML text exactly, including:
- line breaks
- indentation
- overall formatting

## Actual behavior
The YAML block is accepted, but the displayed raw YAML does not match the original multi-line content.

## Repro
Prompt the assistant with a YAML code block such as:

````text
Echo this yaml code block back to me :

```yaml
test:
  - pseudo_yaml_1=true
  - pseudo_yaml_2=false
```
````

## Result
The previous parse warning is gone, but YAML rendering still does not preserve the original multi-line formatting.

## Notes
This looks like a follow-up issue to #1397:
- #1400 fixed parsing
- raw YAML rendering still appears incorrect

<img width="609" height="636" alt="Image" src="https://github.com/user-attachments/assets/265205d1-0d31-4ae8-91bd-78c1fb4980ca" />
