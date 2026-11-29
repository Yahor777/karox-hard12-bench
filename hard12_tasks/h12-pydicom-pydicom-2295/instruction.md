You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Dataset._private_block references wrong dataset instance after deepcopy()

**Describe the bug**
A clear and concise description of what the bug is.


When you deepcopy() a Dataset instance, accessing private elements via the Dataset.private_block() method will yield private elements of the original dataset.

**Expected behavior**
What you expected to happen (please include a reference to the DICOM standard
if relevant).

Accessing A deep copy Dataset's private elements should yield elements from the copy. There should be no links to the original.


**Steps To Reproduce**
How to reproduce the issue. Please include a minimum working code sample, the
traceback (if any) and the anonymized DICOM dataset (if relevant).


```python
from copy import deepcopy
from pydicom import Dataset

# create a dataset with two private tags and create a deep copy
ds_org = Dataset()
block = ds_org.private_block(0x0017, "a_producer", create=True)
block.add_new(0x01, "UN", b"value1")  # add private tag '(0x0017,0x1001)'
block.add_new(0x02, "UN", b"Value2")  # add private tag '(0x0017,0x1002)'

ds = deepcopy(ds_org)

print(f"# {len(ds)} elements in initial dataset:")
for element in ds:
    print(element)

print(f"\n# Removing (0x0017,0x1001) from dataset")
del ds[(0x0017,0x1001)]

print(f"\n# {len(ds)} Elements after removing one:")
for element in ds:
    print(element)

print(f"\n All elements in block created by 'a_producer'. Expecting one: (0x0017,0x1002)")
# Now I want to list all elements in the private block
block = ds.private_block(0x0017, "a_producer", create=False)
for offset in range(0xFF):
    if offset in block:
        print(block[offset])

print(f"\n deleted element (0x0017,0x1001) is suddenly back")
```

**Your environment**
```bash
$ python -m pydicom.env_info

module       | version
------       | -------
platform     | Linux-6.8.0-94-generic-x86_64-with-glibc2.39
Python       | 3.13.2 (main, Mar 17 2025, 21:02:54) [Clang 20.1.0 ]
pydicom      | 3.0.1
gdcm         | _module not found_
jpeg_ls      | _module not found_
numpy        | 2.4.0
PIL          | 11.3.0
pylibjpeg    | _module not found_
openjpeg     | _module not found_
libjpeg      | _module not found_
```

