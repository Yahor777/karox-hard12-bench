You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Restrict access to some pages to the members of the `RSE Team` group

While many things in ProCAT are meant to be public to showcase the work we do, some would be better to keep restricted to the members of the `RSE Team` group.

The following views should be updated such that only members of the RSE Team can access them:

- Funding: https://github.com/ImperialCollegeLondon/proCAT/blob/aeda2fea1fc1e610e6d402efc9adc408f135c0d5/main/views.py#L67
- Capacity: https://github.com/ImperialCollegeLondon/proCAT/blob/aeda2fea1fc1e610e6d402efc9adc408f135c0d5/main/views.py#L75
- Project Detail: https://github.com/ImperialCollegeLondon/proCAT/blob/aeda2fea1fc1e610e6d402efc9adc408f135c0d5/main/views.py#L112
- Funding detail: https://github.com/ImperialCollegeLondon/proCAT/blob/aeda2fea1fc1e610e6d402efc9adc408f135c0d5/main/views.py#L135


Using a mixing like in the following example might work as we want. More information [in the docs](https://docs.djangoproject.com/en/5.2/topics/auth/default/#django.contrib.auth.mixins.UserPassesTestMixin). 

```python
from django.contrib.auth.mixins import UserPassesTestMixin
from django.views.generic import View
from django.http import HttpResponseForbidden

class GroupRequiredMixin(UserPassesTestMixin):
    group_name = None

    def test_func(self):
        return self.request.user.groups.filter(name=self.group_name).exists() or self.request.user.is_superuser

class MyView(GroupRequiredMixin, View):
    group_name = 'Editors'

    def get(self, request, *args, **kwargs):
        return HttpResponse("Welcome, Editors!")
```
