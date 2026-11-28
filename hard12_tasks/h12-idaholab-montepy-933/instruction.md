You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Cannot nullify Cell.universe

## Bug Description

A cell's universe attribute cannot be set to `None` or deleted, essentially forcing `Cell.universe` to always be set to something once it has been set.

A new `Cell` is instantiated with a null universe attribute.


## To Reproduce

<!-- A short code snippet of what you have ran. Please change or remove any specific values or anything that can't be public. For example: --> 

``` python
>>> import montepy
>>> c = montepy.Cell("1 0 +1 imp:p=0")
>>> c.universe is None
True
>>> c.universe = None
TypeError
>>> del c.universe
AttributeError
```

## Error Message 

First error:

<details closed> 

``` python
>>> c.universe = None
Traceback (most recent call last):
  File "<python-input-2>", line 1, in <module>
    c.universe = None
    ^^^^^^^^^^
  File "./montepy/mcnp_object.py", line 49, in wrapped
    add_line_number_to_exception(e, self)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "./montepy/exceptions.py", line 235, in add_line_number_to_exception
    raise error
  File "./montepy/mcnp_object.py", line 41, in wrapped
    return func(*args, **kwargs)
  File "./montepy/mcnp_object.py", line 150, in __setattr__
    descriptor.__set__(self, value)
    ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "./montepy/mcnp_object.py", line 49, in wrapped
    add_line_number_to_exception(e, self)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "./montepy/exceptions.py", line 259, in add_line_number_to_exception
    raise error.with_traceback(trace)
  File "./montepy/mcnp_object.py", line 41, in wrapped
    return func(*args, **kwargs)
  File "./montepy/cell.py", line 258, in universe
    raise TypeError("universe must be set to a Universe")
TypeError: universe must be set to a Universe

Error came from CELL: 1, mat: 0, DENS: None from an unknown file.
```
</details>

Second error:

<details closed>

``` python
>>> del c.universe
Traceback (most recent call last):
  File "<python-input-5>", line 1, in <module>
    del c.universe
        ^^^^^^^^^^
AttributeError: property 'universe' of 'Cell' object has no deleter
```
</details>

## Version

 - Version 1.3.0


