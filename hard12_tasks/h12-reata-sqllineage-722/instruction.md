You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Missing Column-Level Lineage when using "TITLE" Phrase with Teradata

**Describe the bug**
* A Column-Level Lineage is missing when we use the "TITLE" Phrase in a create view statement with Teradata. 

**SQL**

```sql
CREATE VIEW an_client_desc AS SELECT id, name, region (TITLE 'REGION DU CLIENT') FROM TEST_DATA."client" c WHERE c.region = 'AN';
```

**To Reproduce**
*Note here we refer to SQL provided in prior step as stored in a file named `test.sql`*

- Run the command :
```shell
sqllineage -v -f test.sql --dialect=teradata -l column
```

```
<default>.an_client_desc.id <- test_data.client.id
<default>.an_client_desc.name <- test_data.client.name
```

- Remove `(TITLE 'REGION DU CLIENT')` from the `test.sql` file and run again the command :

```sql
CREATE VIEW an_client_desc AS SELECT id, name, region FROM TEST_DATA."client" c WHERE c.region = 'AN';
```

```shell
sqllineage -v -f test.sql --dialect=teradata -l column
```

```
<default>.an_client_desc.id <- test_data.client.id
<default>.an_client_desc.name <- test_data.client.name
<default>.an_client_desc.region <- test_data.client.region
```

**Expected behavior**
According to [the Teradata documentation](https://docs.teradata.com/r/Enterprise_IntelliFlex_VMware/SQL-Data-Types-and-Literals/Data-Type-Formats-and-Format-Phrases/TITLE/Examples/Example-Using-the-TITLE-Phrase-in-a-SELECT-Statement), the "TITLE" Phrase in this place is only used to rename the column in the printable result.
It should be ignored and the column lineage should be done with their technicals names like in the second command result.

**Python version (available via `python --version`)**
 - 3.13.1

**SQLLineage version (available via `sqllineage --version`):**
 - 1.5.4

