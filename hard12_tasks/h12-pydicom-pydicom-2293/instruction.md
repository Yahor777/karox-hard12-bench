You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Duplicate Tags in File Meta Cause Exception in dcmwrite

**Describe the bug**
pydicom generates a TypeError exception when reading a DICOM file with duplicate file meta tags and then immediately writing the DICOM to a byte buffer using dcmwrite.

**Expected behavior**
If the DICOM file is considered invalid due to duplicate file meta tags, it should generate an exception on read, not on write.

**Steps To Reproduce**
The following code snippet using the attached file will reproduce the exception:

```python
from io import BytesIO
import pydicom
import pydicom.filebase

with BytesIO() as buffer:
    dataset = pydicom.filebase.DicomFileLike(buffer)
    dcm_obj: pydicom.FileDataset = pydicom.dcmread('40673683948.dcm')
    pydicom.dcmwrite(dataset, dcm_obj)
```

The exception traceback:

```bash
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'BytesIO' is not defined. Did you mean: 'bytes'?
>>> from io import BytesIO
>>> with BytesIO() as buffer:
...   dataset = pydicom.filebase.DicomFileLike(buffer)
...   dcm_obj: pydicom.FileDataset = pydicom.dcmread('/home/dbigler/Downloads/Write-Exception/40673683948.dcm')
...   pydicom.dcmwrite(dataset, dcm_obj)
... 
Traceback (most recent call last):
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/tag.py", line 29, in tag_in_exception
    yield
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/filewriter.py", line 826, in write_dataset
    write_data_element(fp, get_item(tag), dataset_encoding)
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/filewriter.py", line 716, in write_data_element
    fp.write(bytes(vr, default_encoding))
TypeError: encoding without a string argument

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/filewriter.py", line 1436, in dcmwrite
    write_file_meta_info(fp, file_meta, enforce_standard=enforce_file_format)
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/filewriter.py", line 980, in write_file_meta_info
    write_dataset(buffer, file_meta)
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/filewriter.py", line 825, in write_dataset
    with tag_in_exception(tag):
  File "/usr/lib/python3.10/contextlib.py", line 153, in __exit__
    self.gen.throw(typ, value, traceback)
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/tag.py", line 33, in tag_in_exception
    raise type(exc)(msg) from exc
TypeError: With tag (0002,0016) got exception: encoding without a string argument
Traceback (most recent call last):
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/tag.py", line 29, in tag_in_exception
    yield
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/filewriter.py", line 826, in write_dataset
    write_data_element(fp, get_item(tag), dataset_encoding)
  File "/home/dbigler/Development/webvaria/.venv/lib/python3.10/site-packages/pydicom/filewriter.py", line 716, in write_data_element
    fp.write(bytes(vr, default_encoding))
TypeError: encoding without a string argument
```

**Workaround**
The following code snippet will eliminate the exception:

```python
from io import BytesIO
import pydicom
import pydicom.filebase

with BytesIO() as buffer:
    dataset = pydicom.filebase.DicomFileLike(buffer)
    dcm_obj: pydicom.FileDataset = pydicom.dcmread('40673683948.dcm')
    print(dcm_obj)
    pydicom.dcmwrite(dataset, dcm_obj)
```

**Your environment**
Please use the `pydicom.env_info` module (available in **pydicom 2 or later**)
to gather information about your environment and paste it into the issue:

```bash
module       | version
------       | -------
platform     | Linux-6.17.9-76061709-generic-x86_64-with-glibc2.35
Python       | 3.10.12 (main, Jan  8 2026, 06:52:19) [GCC 11.4.0]
pydicom      | 3.0.1
gdcm         | 3.2.2
jpeg_ls      | 1.5.1
numpy        | 2.2.6
PIL          | 12.1.0
pylibjpeg    | _module not found_
openjpeg     | _module not found_
libjpeg      | _module not found_
```

