You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Verifier doesn't use branch conditions when checking call-site preconditions

## Summary

The verifier's call-site precondition checking (E501) does not incorporate branch conditions (path conditions from enclosing `if`/`match` expressions) into the SMT context. This means verified recursive functions with non-trivial `requires` clauses guarded by `if` conditions produce false positives.

## Example

```vera
private fn loop(@Nat, @Nat -> @Unit)
  requires(@Nat.0 <= @Nat.1)
  ensures(true)
  effects(<IO>)
{
  IO.print(fizzbuzz(@Nat.0));
  if @Nat.0 < @Nat.1 then {
    loop(@Nat.1, @Nat.0 + 1)   -- E501: false positive
  } else {
    ()
  }
}
```

The verifier reports `E501: Call to 'loop' may violate the callee's precondition` with counterexample `@Nat.0 = 0, @Nat.1 = 0`. But `@Nat.0 = 0, @Nat.1 = 0` fails the `if` guard (`0 < 0` is false), so the recursive call is unreachable under that assignment.

## Root cause

In `smt.py:_translate_if()`, branch translation uses `z3.If(cond, then, else_)` without adding `cond` as a solver assumption during then-branch translation (or `Not(cond)` for else). When call-site preconditions are checked in `_translate_call_with_info()`, the path conditions are absent from the solver context.

The infrastructure for this already exists in `verifier.py:_walk_for_calls()`, which correctly threads `z3_path_conds` through if/match branches for `decreases` verification. The same pattern needs to be extended to general call-site precondition checking.

## Spec reference

Chapter 6, Section 6.4.2: "the caller's current context implies the callee's precondition." Branch conditions are part of the current context.

## Proposed fix

Add solver push/pop around branch translation in `_translate_if()`:

```python
def _translate_if(self, expr, env):
    cond = self.translate_expr(expr.condition, env)
    
    self.solver.push()
    self.solver.add(cond)
    then = self.translate_expr(expr.then_branch, env)
    self.solver.pop()
    
    self.solver.push()
    self.solver.add(z3.Not(cond))
    else_ = self.translate_expr(expr.else_branch, env)
    self.solver.pop()
    
    return z3.If(cond, then, else_)
```

Similar treatment needed for match expressions.
