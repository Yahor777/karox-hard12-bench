You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Add customization options for MSI installers

### What is the problem or limitation you are having?

MSI installers have a number of places where branding could be applied:
1. A splash image on the first page of the install wizard
2. A banner image on the top of every installer panel
3. The icon for the installer itself

However, Briefcase only provides the "default" images for each of these options.

### Describe the solution you'd like

Briefcase should provide a way for a project to define its own images for splash, banner and installer icons on MSI installers.

### Describe alternatives you've considered

-

### Additional context

Briefcase has existing tooling to customise icons - `installer_icon` and `installer_background` both exist. Adding `installer_splash` might make sense.

The MSI template already has the customisation options present (commented out). It's not clear if it would be best to *always* have these images, or if we should fall back to defaults if the images aren't explicitly specified.
