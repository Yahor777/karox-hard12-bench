You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Use a stronger verification for the existence of an Android emulator system image

### Describe the bug

As shown in https://github.com/beeware/briefcase/issues/1893, the current check in Briefcase for the existence of a system image is too weak. It only confirms an assumed filesystem path [exists](https://github.com/beeware/briefcase/blob/580977d3d0e765e6a3a10ef1556305ed0d826170/src/briefcase/integrations/android_sdk.py#L758) to verify a system image has been previously downloaded and is available.

In at least some failure modes, this filesystem path can exist while the system image is not wholly available. This failure mode will be quite difficult for users without Android SDK knowledge to recover from since Briefcase will attempt to use the system image with `avdmanager` to create an AVD...which will fail:
```
           >>> Running Command:                                                                                                                                    subprocess.py:827
           >>>     'C:\Users\user\AppData\Local\BeeWare\briefcase\Cache\tools\android_sdk\cmdline-tools\12.0\bin\avdmanager.bat' --verbose create avd --name     subprocess.py:827
           beePhone --abi x86_64 --package 'system-images;android-31;default;x86_64' --device pixel                                                                                 
           >>> Working Directory:                                                                                                                                  subprocess.py:827
           >>>     d:\temp\beeware\myapp                                                                                                                         subprocess.py:827
           >>> Environment Overrides:                                                                                                                              subprocess.py:827
           >>>     ANDROID_HOME=C:\Users\user\AppData\Local\BeeWare\briefcase\Cache\tools\android_sdk                                                            subprocess.py:827
           >>>     ANDROID_SDK_ROOT=C:\Users\user\AppData\Local\BeeWare\briefcase\Cache\tools\android_sdk                                                        subprocess.py:827
           >>>     JAVA_HOME=C:\Users\user\AppData\Local\BeeWare\briefcase\Cache\tools\java17                                                                    subprocess.py:827
           >>>     XDG_CONFIG_HOME=None                                                                                                                            subprocess.py:827
[22:11:24] >>> Command Output:                                                                                                                                     subprocess.py:827
           >>>     Loading local repository...                                                                                                                     subprocess.py:827
           >>>     [=========                              ] 25% Loading local repository...                                                                       subprocess.py:827
           >>>     [=========                              ] 25% Fetch remote repository...                                                                        subprocess.py:827
           >>>     [=======================================] 100% Fetch remote repository...                                                                       subprocess.py:827
           >>>                                                                                                                                                     subprocess.py:827
           >>>     Error: Package path is not valid. Valid system image paths are:                                                                                 subprocess.py:827
           >>>     null                                                                                                                                            subprocess.py:827
           >>> Return code: 1                                                                                                                                      subprocess.py:827
           Creating Android emulator beePhone... errored                                                                                                         android_sdk.py:1188
```

### Steps to reproduce

The error can be manufactured by simply deleting the contents of the system image directory within the Android SDK and then attempting to use Briefcase to create a new AVD to run with the emulator.

### Expected behavior

Briefcase's check for a system image should align with `avdmanager`'s conclusion about the availability of a system image. My guess is `avdmanager` is using a check similar to below to ensure a specific system image is available.

```
> ~/.cache/briefcase/tools/android_sdk/cmdline-tools/12.0/bin/sdkmanager --list_installed
[=======================================] 100% Fetch remote repository...       
Installed packages:
  Path                                    | Version | Description                    | Location                               
  -------                                 | ------- | -------                        | -------                                
  emulator                                | 34.2.15 | Android Emulator               | emulator                               
  platform-tools                          | 35.0.1  | Android SDK Platform-Tools     | platform-tools                         
  system-images;android-31;default;x86_64 | 5       | Intel x86_64 Atom System Image | system-images/android-31/default/x86_64
```
Ideally, though, perhaps, we'd have a more machine-parseable version of this output...

### Screenshots

_No response_

### Environment

- Operating System: Win 11
- Python version: 3.11
- Software versions:
  - Briefcase: 0.3.19


### Logs

https://github.com/user-attachments/files/16073483/briefcase.2024_07_02-22_11_24.run.log

### Additional context

_No response_
