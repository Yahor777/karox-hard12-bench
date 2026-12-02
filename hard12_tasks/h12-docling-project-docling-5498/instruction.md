You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

PDF: a line-final hyphen after an uppercase abbreviation is dropped

### Bug

#4387 keeps a line-final hyphen in two shapes that hyphenation cannot make: after a single-character token, and before a digit. A third shape is still dropped: a hyphen between an uppercase letter and a lowercase continuation. This hyphen joins a word to an abbreviation (`DNA-binding`, `EØS-rettslige`). It is not a hyphenation break: in uppercase text, the continuation of a break is also uppercase (`INFOR-` / `MATION`).

Public documents, on `main` (825c7745), `do_ocr=False`:

| PDF | page | `main` | printed |
|---|---|---|---|
| Supreme Court of Norway, [HR-2025-2425-A](https://www.domstol.no/globalassets/upload/hret/avgjorelser/2025/desember/hr-2025-2425-a.pdf) | 16 | `EØSrettslige` | `EØS-rettslige` |
| Public procurement complaints board, [KOFA 2022/1807](https://www.klagenemndssekretariatet.no/wp-content/uploads/2023/01/2022_1807-8-Klagenemndas-avgjorelse.pdf) | 3 | `EØSterskelverdien` | `EØS-terskelverdien` |

I reported both in #4151 ([comment](https://github.com/docling-project/docling/issues/4151#issuecomment-5975643049)) and offered this follow-up.

Expected: the hyphen stays. The rule needs no vocabulary, and it applies at the same two sites as #4387: `PageAssembleModel.sanitize_text` and `ReadingOrderModel._merge_elements`.

I can open a PR.

### Steps to reproduce

```python
from docling.models.stages.page_assemble.page_assemble_model import (
    PageAssembleModel,
    PageAssembleOptions,
)

model = PageAssembleModel(options=PageAssembleOptions())
print(model.sanitize_text(["the DNA-", "binding domain"]))
# the DNAbinding domain
print(model.sanitize_text(["EØS-", "rettslige"]))
# EØSrettslige
```

Expected: `the DNA-binding domain` and `EØS-rettslige`.

### Docling version

`main` (825c7745)

### Python version

Python 3.11.18

