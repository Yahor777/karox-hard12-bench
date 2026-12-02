You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

fenced_code + attr_list: boolean options like linenums crash with "cannot serialize" when codehilite is not enabled

With `fenced_code` and `attr_list` enabled but `codehilite` not enabled, any of the boolean options on a fenced block crashes:

```python
import markdown
src = "``` { .python linenums }\nprint(1)\n```"
markdown.markdown(src, extensions=["fenced_code", "attr_list"])
```

```
TypeError: cannot serialize None (type NoneType)
```

Same thing with the explicit forms:

| Attribute | Result |
|---|---|
| `linenums` | `cannot serialize None` |
| `linenums=true` | `cannot serialize True (type bool)` |
| `linenums="1"` | `cannot serialize True (type bool)` |
| `guess_lang`, `noclasses` | `cannot serialize None` |
| `data-x` (not a boolean option) | works |

With `codehilite` also enabled, all of these work fine.

From what I can tell, `handle_attrs()` runs every key in `bool_options` (`linenums`, `guess_lang`, `noclasses`, `use_pygments`) through `parseBoolValue()`, so the config value becomes `True`, `False` or `None`. When Pygments isn't used, those values are written straight into the `<code>` tag:

```python
f' {sanitize_name(k)}="{_escape_attrib_html(v)}"'
```

and `_escape_attrib_html()` only handles strings.

I'm not sure which output you'd prefer (drop the codehilite-only options, or write them as strings), but it probably shouldn't raise. This isn't new: 3.11.2 crashes the same way.

Versions: Markdown 3.11.3 and master (4177c1b), Python 3.14.2, Windows 11.

