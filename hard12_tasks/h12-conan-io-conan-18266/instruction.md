You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[feature] Provide `conanrun.env` file when using `VirtualRunEnv` generator.

I use VSCode with [CMake-Tools](https://github.com/microsoft/vscode-cmake-tools) plugin to write/debug the CMake project. After the executable is generated, it needs to find those **DLL** files on Windows when using `xxx:shared=True` option. If we don't want to use **[imports](https://docs.conan.io/en/latest/reference/conanfile_txt.html#imports)** section to copy those DLL file to where executable locates, we can use `VirtualRunEnv` generator to use `PATH` to find them. According to the reply: https://github.com/conan-io/conan/issues/11040#issuecomment-1101357775

> Yes, you could use the VirtualRunEnv generator, to generate scripts that will add those paths to the PATH and after sourcing those generated scripts the system will find the dll's for those libraries, please check the [VirtualRunEnv documentation](https://docs.conan.io/en/latest/reference/conanfile/tools/env/virtualrunenv.html) for more detailed information.

However, although `VirtualRunEnv` generators provide scripts(`conanrun.(bat|sh)`) to setup the environment variables, it seems that VSCode doesn't provide the features to preload those `*.bat` or `*.sh` file in `launch.json`, dynamically. The only way to do that is to use `envFile` option to load `*.env` file to setup environment.

If `VirtualRunEnv` generator can generate `conanrun.env` additionally, that would be helpful when using `launch.json` to debug the executable. For example:

![image](https://user-images.githubusercontent.com/71438617/163899736-b94b43a6-8616-463c-9474-5c2d32117973.png)
