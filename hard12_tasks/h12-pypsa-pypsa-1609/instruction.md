You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

`ConsistencyError: [..] smaller maximum than minimum operational limit` on `p_min_pu = p_max_pu`

### Version Checks (indicate both or one)

- [x] I have confirmed this bug exists on the lastest [release](https://github.com/pypsa/pypsa/releases) of PyPSA.

- [ ] I have confirmed this bug exists on the current [`master`](https://github.com/pypsa/pypsa/tree/master) branch of PyPSA.


### Issue Description

This consistency error is triggered when `p_min_pu = p_max_pu`:

```python
ConsistencyError: The element ES00 nuclear-2030 of links has a smaller maximum than minimum operational limit which can lead to infeasibility for the following snapshots:
DatetimeIndex(['2009-06-15 03:00:00', '2009-06-15 05:00:00',
               '2009-06-15 09:00:00', '2009-06-15 15:00:00',
               '2009-06-15 17:00:00', '2009-06-15 19:00:00',
               '2009-06-16 00:00:00', '2009-06-16 04:00:00',
               '2009-06-16 06:00:00', '2009-06-16 09:00:00',
               ...
               '2009-08-01 05:00:00', '2009-08-01 08:00:00',
               '2009-08-01 15:00:00', '2009-08-01 17:00:00',
               '2009-08-01 21:00:00', '2009-08-02 00:00:00',
               '2009-08-02 07:00:00', '2009-08-02 09:00:00',
               '2009-08-02 14:00:00', '2009-08-02 17:00:00'],
              dtype='datetime64[ns]', name='snapshot', length=296, freq=None)
```

where it turns out that those snapshots...
```python
pd.concat([
    n_merged.c.links.dynamic["p_min_pu"]["ES00 nuclear-2030"].rename("p_min_pu"),
    n_merged.c.links.dynamic["p_max_pu"]["ES00 nuclear-2030"].rename("p_max_pu"),
], axis=1).where(lambda x: x["p_min_pu"] >= x["p_max_pu"], other=np.nan).dropna()
```

are where lower and upper limit are equal:

<img width="325" height="354" alt="Image" src="https://github.com/user-attachments/assets/3bbd6451-77c4-4ffb-a09e-8b8488b2ab9f" />

If this situation is a concern for the optimisation, then the error message should be adjusted (from "smaller maximum than minimum" to "smaller or equal maximum than minimum"). If it is not a concern for the optimisation (what I think is the case), then the check should only trigger on real `p_max_pu < p_min_pu`.



### Reproducible Example

```python
-
```

### Expected Behavior

-

### Installed Versions

<details>
Replace this line.
</details>-

