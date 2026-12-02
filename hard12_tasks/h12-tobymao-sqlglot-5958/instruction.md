You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Missing Set Expression values in Snowflake with non-standard SQL updates

With parse_one(sql, read="snowflake")

Version: 27.11.0

**Fully reproducible code snippet**
```
python3 -c "
import sqlglot
sql = '''
update sometesttable u
from (select 5195 as new_count, '01bee1e5-0000-d31e-0000-e80ef02b9f27' query_id ) b
set qry_hash_count = new_count
where u.sample_query_id  = b.query_id
;
'''
try:
    ast = sqlglot.parse_one(sql, read='snowflake')
    print('SUCCESS: Parsed successfully!')
    print(f'AST type: {type(ast)}')
    
    # Try to extract SET columns
    set_expressions = ast.args.get('expressions', [])
    print(f'Found {len(set_expressions)} SET expressions')
    for expr in set_expressions:
        print(f'  - {expr}')
        
except Exception as e:
    print(f'ERROR: {e}')
"
```

**Official Documentation**
Snowflake Docs don't mention this capability, but I tested and does work.

