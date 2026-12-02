You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Add option for request response

### What is the feature?

When using either `publish_all_items` or `_publish_item` from the `FabricWorkspace` class, add an optional argument that returns the request response instead of returning None.

### Additional context

When creating an item "manually", you get a response. Add the option to get this when using the built in `_publish_item` or `publish_all_items` functions.

Could look like this:

    def _publish_item(
        self,
        item_name: str,
        item_type: str,
        exclude_path: str = r"^(?!.*)",
        func_process_file: Optional[callable] = None,
        response: bool = False,
        **kwargs,
    ) -> Optional[dict]:


