You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Dyadics and vectors do not pretty print well.

Using this script: https://gist.github.com/moorepants/8f0729c1a545945c10e01231f49e2200

```
In [3]: IT.simplify()
Out[3]: 
I_Hxx f_x⊗f_x + I_Hxz f_x⊗f_z +                          2        
I_Hyy⋅m_H + I_Hyy⋅m_W + d ⋅m_H⋅m_W
──────────────────────────────────
            m_H + m_W              f_y⊗f_y + I_Hxz f_z⊗f_x +                          2        
I_Hzz⋅m_H + I_Hzz⋅m_W + d ⋅m_H⋅m_W
──────────────────────────────────
            m_H + m_W              f_z⊗f_z

In [4]: To.pos_from(o)
Out[4]: 
m_H⋅x_H + m_W⋅(d + x_H)
───────────────────────
       m_H + m_W        f_x + m_H⋅y_H + m_W⋅y_H
─────────────────
    m_H + m_W     f_y + m_H⋅z_H + m_W⋅z_H
─────────────────
    m_H + m_W     f_z
```

This seems likely due to the fractions.

