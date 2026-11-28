You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

`DownloaderInterface._active_downloads` function returns wrong value

<!--

Thanks for taking an interest in Scrapy!

If you have a question that starts with "How to...", please see the Scrapy Community page: https://scrapy.org/community/.
The GitHub issue tracker's purpose is to deal with bug reports and feature requests for the project itself.

Keep in mind that by filing an issue, you are expected to comply with Scrapy's Code of Conduct, including treating everyone with respect: https://github.com/scrapy/scrapy/blob/master/CODE_OF_CONDUCT.md

The following is a suggested template to structure your issue, you can find more guidelines at https://doc.scrapy.org/en/latest/contributing.html#reporting-bugs

-->
### Description

After running for some time, `len(self.downloader.slots[slot].active)` always becomes `0` because the slot is removed from `active` prematurely. This leads to incorrect scheduling behavior when downloading from multiple domains.

For example:

```python
def stats(self, possible_slots: Iterable[str]) -> list[tuple[int, str]]:
    return [(self._active_downloads(slot), slot) for slot in possible_slots]
```

This function eventually always returns:

```python
[(0, Slot(domain1, ...)), (0, Slot(domain2, ...))]
```

As a result, `pop()` consistently selects requests from `domain1`, causing starvation of other domains.

---

### Steps to Reproduce

1. Yield requests from two different domains, e.g., `domain1` and `domain2`.
2. After the spider runs for a while, check `engine._slot.inprogress`.
   It will contain only requests from `domain1`.
3. Inspect `self._downloader_interface.stats(self.pqueues)`.
   You will observe that `len(self.downloader.slots[slot].active)` is always `0`.

---

### Expected Behavior

`engine._slot.inprogress` should contain requests from both `domain1` and `domain2`, allowing them to be downloaded concurrently according to Scrapy's slot-based concurrency mechanism.

---

### Actual Behavior

Only requests from `domain1` are downloaded.
Because `_active_downloads(slot)` always returns `0` for all slots, the scheduler consistently pops requests from the first slot (`domain1`), resulting in domain starvation.

---

### Reproducibility

Occurs 100% of the time after the crawler runs for a while.

---

### Additional Notes

The issue appears to be caused by slots being removed from `active` too early, which makes the downloader activity statistics inaccurate and breaks fair domain scheduling.


### Versions

Please paste here the output of executing `scrapy version --verbose` in the command line.

### Additional context

Any additional information, configuration, data or output from commands that might be necessary to reproduce or understand the issue. Please try not to include screenshots of code or the command line, paste the contents as text instead. You can use [GitHub Flavored Markdown](https://help.github.com/en/articles/creating-and-highlighting-code-blocks) to make the text look better.

