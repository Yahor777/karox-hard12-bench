You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Preserve case when writing surface cards

**Is your feature request related to a problem? Please describe.**
Presently, MontePy converts surface cards to UPPERCASE when writing out an input.

**Describe the solution you'd like**
Preserve the original case.


**MCNP input file snippet**

original:
```
Case-sensitive example
C Cells
1   1 -1.0    -1  
2   1 -0.5    -2 +1
3   0            +2

c Surfaces get changed
1    sO 0
2    So 2

c Data
m1      8016.71c  2-02 $ comment 1
        8017.71c  9-09 $ comment 2
imp:p   2 1 0 
mode p
nps 1
```


after writing:
```
Case-sensitive example
C Cells
1   1 -1.0    -1  
2   1 -0.5    -2 +1
3   0            +2

c Surfaces get changed
1    SO 0
2    SO 2

c Data
m1      8016.71c  2-02 $ comment 1
        8017.71c  9-09 $ comment 2
imp:p   2 1 0 
mode p
nps 1
```



