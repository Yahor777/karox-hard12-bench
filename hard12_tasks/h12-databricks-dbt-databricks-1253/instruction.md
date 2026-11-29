You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Re-executing DBT run + build on MVs is always triggering CREATE queries

### Describe the bug
After initially executing dbt run/dbt build on an MV model to create it, subsequent runs are re-triggering a create query instead of a refresh. I configured

### Steps To Reproduce

Step 1: Create a materialized view model
Step 2: Execute dbt run or dbt build on it (triggers a create query)
Step 3: Execute dbt run or dbt build on it again (in-correctly retriggers a create query)


### Expected behavior
Re-ececuting dbt run or dbt build on an un-changed MV should trigger a refresh stmt instead of a create stmt.

### Screenshots and log output
I see CREATE STMTs running instead of REPLACE.

### System information
Core:
  - installed: 1.10.11
  - latest:    1.10.13 - Update available!

  Your version of dbt-core is out of date!
  You can find instructions for upgrading here:
  https://docs.getdbt.com/docs/installation

Plugins:
  - databricks: 1.10.14 - Up to date!
  - spark:      1.9.3   - Up to date!


**The operating system you're using:**
M3 Macbook Pro

**The output of `python --version`:**
Python 3.11.10

### Additional context
This was claimed to have been resolved in 1.10.13 based on the changelog (https://github.com/databricks/dbt-databricks/releases/tag/v1.10.13), but it seems the changes only touched the functionality of Streaming Tables. I can work on a fix with some guidance. Have not contributed to this repo before

