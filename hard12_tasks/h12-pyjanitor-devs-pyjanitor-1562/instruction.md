You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

handle ($12.3) type of string in currency conversion

# Brief Description

enhance currency conversion using 'accounting' to support common excel negative currency strings like ($12.3)

I would like to propose...

# Example API

uses existing currency conversion function when handling the 'accounting' format with the following code to handle currency strings - minor edit on existing code makes it more useful


```python
    outcome = (
        df[column_name].astype(str)
        .str.strip()
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.replace(")", "", regex=False)
        .str.replace("(", "-", regex=False)
        .replace({"-": 0.0})
        .astype(float)
    )
    return df.assign(**{column_name: outcome})
# ...
```

