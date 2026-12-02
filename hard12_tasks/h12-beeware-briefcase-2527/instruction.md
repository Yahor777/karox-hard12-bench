You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Delegate ownership of PyScript, Shoelace and Bootstrap to Toga / GUI Toolkit

Initial discussion at #2283 

### What is the problem or limitation you are having?

Briefcase currently owns the configuration of frontend web dependencies PyScript, Shoelace, and Bootstrap, via hardcoded values in the Briefcase Web Template. This tightly couples Toga (and other Web GUI Toolkits) to Briefcase and the Web Template, creating several limitations:

- GUI toolkits like Toga cannot define or upgrade their own runtime stack without changes in Briefcase/Web Template.  
- PyScript configuration is entangled with Web Template logic, preventing clear version control or modular updates.  
- Toolkit-level concerns (runtime versions, UI styling) are mixed with packaging-level concerns (wheels, app paths), which hinders maintainability and growth of the BeeWare ecosystem.

### Describe the solution you'd like

@caydnn and I propose that we introduce a clear separation of responsibilities between Toga (GUI Toolkit) and Briefcase (Packager) by delegating ownership of runtime dependency configuration and insertion content to Toga/GUI-Toolkit.

Toga and 3rd Party GUI Toolkits would contain a `deployment/` directory containing:

- Base/Template `pyscript.toml` file (similar to the file currently included in the Briefcase Web Template)  
- A `config.toml` file containing a PyScript version for Briefcase configuration  
- `/inserts` directory containing HTML script inserts  
  - In Toga’s case this includes PyScript, Bootstrap and Shoelace headers  
- `/static` directory containing static CSS code  
  - For Toga this will be the current `/static` directory including `toga.css`

During the build process, Briefcase would gather and integrate these resources with `index.html` and other files from the Briefcase Web Template.

### Expected Outcomes

- GUI Toolkits/Toga will have more control over the frontend dependencies  
- Briefcase remains a packager with less focus on defining the internals of a GUI Toolkit  
- Toga maintenance improved through owning dependencies—for example, taking advantage of new features or fixes from dependency updates will now require a single PR to Toga rather than an additional PR to the Briefcase Web Template

Further details for our solution can be found in the comments below.

### Describe alternatives you've considered

- **Considered entirely decoupling PyScript from Briefcase**  
  Not feasible as this will require Toga/GUI Toolkits to package their own PyScript wheels. This would stray from their intended scope.

- **Embedding PyScript version in `pyscript.toml`**  
  Rejected as this is not valid in accordance with PyScript documentation.

- **Keeping dependency configuration in Briefcase/Briefcase Web Template**  
  Limits GUI toolkit flexibility and creates difficulty in maintaining Toga.

- **Using deep nested folders (e.g., `deploy/configs/`)**  
  Rejected as this nested structure is unnecessary.

### Additional context

- We will need to coordinate with @mEp3ii2 and @JMah007 and their "dev web" mode as our changes to the build process will impact their work.
- This work builds upon the following PRs by @freakboy3742 
  - briefcase#1285: Insert system
  - toga#1945: Insert refactor for Toga
  - briefcase-web-static-template#9: Insert marker support
