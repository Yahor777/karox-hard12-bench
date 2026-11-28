You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

More comprehensive checks for grid type in `parse_grid_type`

Current implementation uses a chain of `if` statements to see whether a variable name exists within our input dataset and is too generic. Only the check for the UGRID conventions has a separate helper function. Each grid format should have a more robust helper function to check whether the input grid matches the respective grid format.

Additionally, exception handling for cases where an input grid is incompatible with our encodings should be done here, outside of the I/O modules (`_scrip.py`, `_mpas.py,` etc)

### Current Implementation
```Python
def parse_grid_type(dataset):
   # exodus with coord or coordx
    if "coord" in dataset:
        mesh_type = "exo"
    elif "coordx" in dataset:
        mesh_type = "exo"
    # scrip with grid_center_lon
    elif "grid_center_lon" in dataset:
        mesh_type = "scrip"
    # ugrid topology
    elif _is_ugrid(dataset):
        mesh_type = "ugrid"
    elif "verticesOnCell" in dataset:
        mesh_type = "mpas"
    else:
        raise RuntimeError(f"Could not recognize dataset format.")
    return mesh_type
```
### Expected Implementation 
```Python
def parse_grid_type(dataset):
    if _is_exo(dataset):
        mesh_type = "exo"
    elif _is_scrip(dataset):
        mesh_type = "scrip"
    elif _is_ugrid(dataset):
        mesh_type = "ugrid"
    elif _is_mpas(dataset):
        mesh_type = "mpas"
    else:
        raise RuntimeError(f"Could not recognize dataset format.")
    return mesh_type
