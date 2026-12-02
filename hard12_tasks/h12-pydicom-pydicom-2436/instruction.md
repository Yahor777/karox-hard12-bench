You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Dataset.to_json() writes "Value": [] for an empty sequence

**Describe the bug**
An empty sequence is written to DICOM JSON with an empty "Value" array. PS3.18, F.2.5 says that an attribute that is present but empty (Value Length 0) "shall be preserved in the DICOM JSON attribute object containing no "Value", "BulkDataURI" or "InlineBinary"". pydicom already leaves out "Value" for other empty elements, such as an empty PN or DA.

**Steps To Reproduce**

```python
from pydicom import Dataset

ds = Dataset()
ds.ReferencedImageSequence = []
ds.PatientName = ""
print(ds.to_json())
```

**Expected behavior**

```
{"00081140": {"vr": "SQ"}, "00100010": {"vr": "PN"}}
```

**Actual behavior**

```
{"00081140": {"Value": [], "vr": "SQ"}, "00100010": {"vr": "PN"}}
```

**Your environment**
pydicom 3.1.0.dev0 (main at 1ae0656), Python 3.15.2, macOS

