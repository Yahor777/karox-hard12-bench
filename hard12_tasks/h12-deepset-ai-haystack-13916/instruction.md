You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

feat: add `include_speaker_notes` option to `PPTXToDocument`

**Is your feature request related to a problem? Please describe.**

`PPTXToDocument` only extracts the text shown on the slides. The speaker notes of each slide are skipped.

In many presentations the slides only have short bullet points, and the real information is in the speaker notes. Because the notes are dropped, that information never reaches the `Document`. A RAG pipeline over `.pptx` files can't answer questions about it.

Example: slide 1 shows "Q3 Results / Revenue up". Its speaker notes say "Revenue grew 18% because of the new India launch."

```python
from haystack.components.converters import PPTXToDocument

converter = PPTXToDocument()
print(repr(converter.run(sources=["demo.pptx"])["documents"][0].content))
# 'Q3 Results\nRevenue up\x0cThanks'
```

The notes are missing, so a question like "Why did revenue grow?" can't be answered from this document.

**Describe the solution you'd like**

Add a new keyword-only init parameter, `include_speaker_notes: bool = False`.

When it is `True`, the speaker notes of each slide are added after that slide's text, on the same page (before the `\f` page break). Page numbers used by splitters stay correct.

```python
converter = PPTXToDocument(include_speaker_notes=True)
print(repr(converter.run(sources=["demo.pptx"])["documents"][0].content))
# 'Q3 Results\nRevenue up\nRevenue grew 18% because of the new India launch.\x0cThanks'
```

Details:
- The default is `False`, so the output for existing users doesn't change. Whether `True` would be a better default could be discussed later.
- Slides without notes, or with empty notes, are handled exactly as today.
- The new parameter is included in `to_dict` / `from_dict`.
- No new dependency is needed. `python-pptx` already exposes the notes through `slide.has_notes_slide` and `slide.notes_slide.notes_text_frame.text`.

**Describe alternatives you've considered**

- **Custom converter or post-processing step with `python-pptx`.** This works, but it duplicates `PPTXToDocument` just to read one more field.
- **Always including the notes.** This would silently change the output, and the document IDs, for existing pipelines. An opt-in flag is safer.
- **Notes as a separate field in `meta`.** This keeps them out of the content, but then retrievers and embedders wouldn't use them, and that's the main reason to extract them.
