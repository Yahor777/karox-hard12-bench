You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Split projects table by status

The landing page is the list of projects. I find myself always filtering by status and never bothering about the other options. I think it will be more user friendly to:

- Remove the filtering functionality altogether
- Split the table in 5 tables "pre-filtered", with the appropriate heading and organised in:
  - Active
  - Confirmed
  - Tentative
  - Finished
  - Not done

This probably involves customising the [Project View](https://github.com/ImperialCollegeLondon/proCAT/blob/8eba7192660f0bed7a3805f1a4aebc58ce5cda7e/main/views.py#L35)'s `get_context_data` so it provides the 5 tables, as well as the template so it displays the 5 tables in the right order with the right headings. The [`get_context_data`](https://github.com/ImperialCollegeLondon/proCAT/blob/8eba7192660f0bed7a3805f1a4aebc58ce5cda7e/main/views.py#L118) of the `FundingDetailView` might provide some clues on how to proceed. 
